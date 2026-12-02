// Modified by the Seihai project, 2026-11-19, 2026-11-25: see CHANGES-SEIHAI.md.
#define CATCH_CONFIG_MAIN
#include <catch2/catch_all.hpp>

#include <any>
#include <atomic>
#include <cstdint>
#include <filesystem>
#include <format>
#include <fstream>
#include <memory>
#include <source_location>
#include <string>
#include <string_view>
#include <vector>

#include <CSocket.h>

#include <BabyDI.h>
#include <Server.h>
#include <npcserver/NPCServer.h>
#include <object/Weapon.h>
#include <scripting/IScriptEngine.h>
#include <scripting/Script.h>
#include <scripting/ScriptSystem.h>
#include <scripting/ScriptTypes.h>
#include <scripting/gs1/GS1Variables.h>
#include <scripting/gs1/ScriptEngineGS1.h>
#include <utilities/CommonTypes.h>
#include <utilities/Extents.h>
#include <utilities/Log.h>

using namespace preagonal;
using namespace std::string_literals;
using namespace std::string_view_literals;

std::atomic_bool shutdownProgram{false};

struct ServerFixture
{
	ServerFixture()
	{
		log::networkdump.disabled = true;
		log::npc.disabled = true;
		log::rc.disabled = true;
		log::script.disabled = true;
		log::server.disabled = true;

		BabyDI_RELEASE(Server);
		server = BabyDI_PROVIDE(Server, new Server("test"));
		server->getSettings().set("serverside", true);
		server->loadNPCServer();

		// Link the scripting engine.
		npcServer = server->getNPCServer();
		engine = std::dynamic_pointer_cast<gs1::ScriptEngineGS1>(npcServer->scripting.getScriptEngine(gs1::ScriptEngineGS1::EngineName));

		// Configure NPC-Player.
		const auto player = std::dynamic_pointer_cast<Player>(server->getNPCServer()->getPlayerNPCServer());
		player->constructScriptParameters();

		// Configure Test NPC.
		const auto npc = npcServer->addNPC("door.png"sv, ""sv, nullptr, TilePosition{20.0f, 30.0f}, NPCTYPE_OBJECT);
		npc->name = "Test";
		testNPC = npc->id;

		// Configure Test Clients.
		client = std::make_shared<PlayerClient>(new CSocket(), server->getPlayerIdGenerator().getAvailableId());
		client->setType(PLTYPE_CLIENT2);
		server->addPlayer(client, client->getId());
		npcServer->playerLogin(client);
	}

	// Release the server, so a later test (Catch2 runs them in random order)
	// does not find this one through BabyDI. Script::minify keeps the whole
	// source when a server with an NPC-Server is registered.
	~ServerFixture()
	{
		client.reset();
		engine.reset();
		npcServer.reset();
		BabyDI_RELEASE(Server);
	}

	NPCID testNPC = NPCID_GEN_DATABASE_LOCALN;
	Server* server = nullptr;
	std::shared_ptr<NPCServer> npcServer;
	std::shared_ptr<gs1::ScriptEngineGS1> engine;
	std::shared_ptr<PlayerClient> client;
};

////////////////////////////////////////////////////////////////////////////////

TEST_CASE("Script minify handles block comments at end of input", "[Scripting][Script]")
{
	// Without a registered server: minify the whole script.
	BabyDI_RELEASE(Server);

	SECTION("Unterminated comment consumes the remaining source")
	{
		CHECK(Script::minify("//#CLIENTSIDE\n/*\nfunction onCreated() { echo(1); }") == "//#CLIENTSIDE");
		CHECK(Script::minify("//#CLIENTSIDE\necho(1); /* unfinished") == "//#CLIENTSIDE\necho(1);");
		CHECK(Script::minify("//#CLIENTSIDE\necho(1);\n/* unfinished\necho(2);") == "//#CLIENTSIDE\necho(1);");
	}

	SECTION("Source after a terminated comment is retained")
	{
		CHECK(Script::minify("//#CLIENTSIDE\n/* closed */echo(2);") == "//#CLIENTSIDE\necho(2);");
	}
}

TEST_CASE("Script client bytecode", "[Scripting][Script]")
{
	Script script;
	auto context = std::make_shared<ScriptExecutionContext>();
	context->script = std::make_shared<std::any>(std::vector<uint8_t>{1, 2, 3});
	script.setClientCompiledScript(context);
	REQUIRE(script.getClientSideByteCode() == std::vector<uint8_t>{1, 2, 3});

	context = std::make_shared<ScriptExecutionContext>();
	context->script = nullptr;
	script.setClientCompiledScript(context);
	REQUIRE(script.getClientSideByteCode().empty());

	context = std::make_shared<ScriptExecutionContext>();
	context->script = std::make_shared<std::any>(std::string{"bytecode"});
	script.setClientCompiledScript(context);
	REQUIRE(script.getClientSideByteCode().empty());
}

TEST_CASE("Script minify with block comments", "[Scripting][Script]")
{
	BabyDI_RELEASE(Server);

	// A comment that is closed drops only the comment.
	const auto closed = Script::minify("//#CLIENTSIDE\nmessage before;\n/* a\nb */\nmessage after;\n");
	CHECK(closed.find("message before;") != std::string::npos);
	CHECK(closed.find("message after;") != std::string::npos);
	CHECK(closed.find("b */") == std::string::npos);

	// A comment that is never closed runs to the end of the script. This used to
	// remove_prefix(npos) and loop forever.
	const auto open = Script::minify("//#CLIENTSIDE\nmessage before;\n/* never closed\nmessage gone;\n");
	CHECK(open.find("message before;") != std::string::npos);
	CHECK(open.find("message gone;") == std::string::npos);
	CHECK(open.find("never closed") == std::string::npos);

	// On the last line, with no newline after it.
	const auto last = Script::minify("//#CLIENTSIDE\nmessage before; /* trailing");
	CHECK(last.find("message before;") != std::string::npos);
	CHECK(last.find("trailing") == std::string::npos);
}

TEST_CASE_METHOD(ServerFixture, "Script joins", "[Scripting][IScriptEngine][GS1]")
{
	ScriptEvent created{.type = ScriptEventType::CREATED, .initiator = source::FromPlayer(NPCServerPlayerID)};
	const auto player = npcServer->getPlayerNPCServer();
	player->account.character = Character{};
	player->account.character.nickName = "NPC-Server (Server)";

	npcServer->addClass("TestClass"sv, "if (created) { this.test = 42; }"sv);
	server->getSettings().set("serverside", false);

	SECTION("clientside join hack")
	{
		constexpr std::string_view script = R"(
			//#CLIENTSIDE
			join TestClass;
		)";

		auto npc = server->getNPC(testNPC);
		REQUIRE(npc != nullptr);

		npc->setScript(script);
		REQUIRE_FALSE(npc->getScript().getClientSideScript().empty());
		CHECK(npc->getScript().getClientSideScript() == "//#CLIENTSIDE\xA7;\xA7if (created) { this.test = 42; }"s);
	}

	SECTION("clientside join hack ignores sign")
	{
		constexpr std::string_view script = R"(
			//#CLIENTSIDE
			say2 join TestClass#b
			join TestClass;
			if (created) { say2 join TestClass; }
		)";

		auto npc = server->getNPC(testNPC);
		REQUIRE(npc != nullptr);

		npc->setScript(script);
		REQUIRE_FALSE(npc->getScript().getClientSideScript().empty());
		CHECK(npc->getScript().getClientSideScript() == "//#CLIENTSIDE\xA7say2 join TestClass#b\xA7join TestClass;\xA7if (created) { say2 join TestClass; }"s);
	}
}

// Seihai, 2026-11-25: a copied or moved Script kept views into the other Script's source. A short source sits in the
// std::string's own small-string buffer, so after a move the views pointed into the moved-from object: the lab saw a
// level NPC whose whole script is "sparringzone" go out to a real 2.22 client as 12 bytes of stack memory, and the
// sparring zone was never recognised.
TEST_CASE("Script copies and moves keep views into their own source", "[Scripting][Script]")
{
	BabyDI_RELEASE(Server);
	BabyDI_PROVIDE(Server, new Server("test")); // no NPC-server: the whole script is clientside

	const auto inside = [](const Script& s, std::string_view v) {
		const auto& src = s.getModifiedSource();
		return !v.empty() && v.data() >= src.data() && v.data() + v.size() <= src.data() + src.size();
	};

	SECTION("short source, move-assigned from a temporary")
	{
		Script s;
		s = Script{"lab", ScriptType::NPC, "sparringzone"s};
		CHECK(s.getClientSideScript() == "sparringzone");
		CHECK(inside(s, s.getClientSideScript()));
		CHECK(inside(s, s.getClientSideSource()));
	}

	SECTION("short source, copy-assigned from a Script that is then destroyed")
	{
		Script s;
		{
			const Script src{"lab", ScriptType::NPC, "sparringzone"s};
			s = src;
		}
		CHECK(s.getClientSideScript() == "sparringzone");
		CHECK(inside(s, s.getClientSideScript()));
	}

	SECTION("copy and move construction")
	{
		const Script src{"lab", ScriptType::NPC, "//#CLIENTSIDE\nsetlevel2 a.nw,30,30;"s};
		Script copied{src};
		CHECK(copied.getClientSideScript() == src.getClientSideScript());
		CHECK(inside(copied, copied.getClientSideScript()));
		Script moved{std::move(copied)};
		CHECK(moved.getClientSideScript() == src.getClientSideScript());
		CHECK(inside(moved, moved.getClientSideScript()));
	}

	BabyDI_RELEASE(Server);
}

TEST_CASE_METHOD(ServerFixture, "Saving a weapon does not reload it through the file watcher", "[Scripting][Weapon][FileSystem]")
{
	server->Generation = ServerGeneration::MODERN;
	const auto directory = std::filesystem::temp_directory_path() / std::format("gserver-weapon-save-{}", precise_clock::now().time_since_epoch().count());
	std::filesystem::create_directories(directory);
	const auto fileName = directory / "weaponSaveWatchTest.txt";
	{
		std::ofstream file(fileName);
		file << "GRAWP001\nREALNAME SaveWatchTest\nIMAGE test.png\nSCRIPT\n//#CLIENTSIDE\nfunction onCreated() { echo(\"initial\"); }\nSCRIPTEND\n";
	}

	auto& fileSystem = server->getFileSystemServer();
	fileSystem.addFoldersConfigEntry(fs::FileCategory::WEAPON, directory / "*.txt");
	fileSystem.bind(directory);
	auto weapon = Weapon::loadWeapon(fileName);
	REQUIRE(weapon != nullptr);
	server->getWeaponList()[weapon->name] = weapon;

	const std::string invalidSource = "//#CLIENTSIDE\nfunction onCreated() { echo(\"invalid\")s; }";
	REQUIRE(weapon->updateWeapon("test.png", invalidSource).saveWeapon());
	fileSystem.update();
	CHECK(server->getWeapon(weapon->name) == weapon);

	const auto savedTime = std::filesystem::last_write_time(fileName);
	{
		std::ofstream file(fileName);
		file << "GRAWP001\nREALNAME SaveWatchTest\nIMAGE test.png\nSCRIPT\n//#CLIENTSIDE\nfunction onCreated() { echo(\"external\")s; }\nSCRIPTEND\n";
	}
	std::filesystem::last_write_time(fileName, savedTime + std::chrono::seconds(1));
	fileSystem.update();
	CHECK(server->getWeapon(weapon->name) != weapon);
	CHECK(server->getWeapon(weapon->name)->getScript().getOriginalSource().find("external") != std::string::npos);

	fileSystem.reset();
	std::filesystem::remove_all(directory);
}

TEST_CASE("No-NPC-server scripts without //#CLIENTSIDE still get xa7 line terminators", "[Scripting][Weapon]")
{
	BabyDI_RELEASE(Server);
	BabyDI_PROVIDE(Server, new Server("test")); // no NPC-server

	const Script weapon{"bow", ScriptType::WEAPON, "if (created)\n{\n  setimg bow.png;\n}"s};
	CHECK(weapon.getClientSideScript().find('\n') == std::string_view::npos);
	CHECK(weapon.getClientSideScript().find('\xa7') != std::string_view::npos);

	BabyDI_RELEASE(Server);
}
