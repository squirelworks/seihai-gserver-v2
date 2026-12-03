# Modified by the Seihai project, 2026-11-07, 2026-11-11, 2026-11-12, 2026-11-13, 2026-11-15, 2026-11-16, 2026-11-18, 2026-11-19, 2026-11-20, 2026-11-25, 2026-11-26, 2026-11-27: see CHANGES-SEIHAI.md.
#
#  server/src/CMakeLists.txt
#
#  Copyright 2019 死体
#
#  This file is part of GS2Emu.
#
#  GS2Emu is free software: you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  GS2Emu is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with GS2Emu.  If not, see <http://www.gnu.org/licenses/>.
#

set(
	SOURCES
	"${PROJECT_BINARY_DIR}/server/include/IConfig.h"
	"include/Account.h"
	"include/BabyDI.h"
	"include/IConfig.h.in"
	"include/Server.h"
	"include/addons/AddonHost.h"
	"include/addons/AddonModule.h"
	"include/addons/ServerAddon.h"
	"include/addons/ServerAddonHost.h"
	"include/addons/ServerAddons.h"
	"include/ServerList.h"
	"include/UpdatePackage.h"
	"include/windresrc.h.in"
	"include/animation/GameAni.h"
	"include/filesystem/File.h"
	"include/filesystem/FileSystem.h"
	"include/filesystem/FileSystemTypes.h"
	"include/filesystem/watch/FileWatch.h"
	"include/level/Level.h"
	"include/level/LevelArrow.h"
	"include/level/LevelBaddy.h"
	"include/level/LevelBoardChange.h"
	"include/level/LevelBomb.h"
	"include/level/LevelChest.h"
	"include/level/LevelExplosion.h"
	"include/level/LevelHorse.h"
	"include/level/LevelItem.h"
	"include/level/LevelLink.h"
	"include/level/LevelShoot.h"
	"include/level/LevelSign.h"
	"include/level/LevelTerrain.h"
	"include/level/LevelThrownItem.h"
	"include/level/LevelTiles.h"
	"include/level/LevelTileTypes.h"
	"include/level/Map.h"
	"include/loader/IAccountLoader.h"
	"include/loader/INPCLoader.h"
	"include/loader/LevelLoader.h"
	"include/loader/flatfile/FlatFileAccountLoader.h"
	"include/loader/flatfile/FlatFileNPCLoader.h"
	"include/misc/UPNP.h"
	"include/misc/WordFilter.h"
	"include/network/IPacketHandler.h"
	"include/npcserver/NPCServer.h"
	"include/npcserver/PlayerNPCServer.h"
	"include/object/Character.h"
	"include/object/NPC.h"
	"include/object/Player.h"
	"include/object/ShowImg.h"
	"include/object/Weapon.h"
	"include/player/FileSendLayout.h"
	"include/player/LegacyPlayerProps.h"
	"include/player/PlayerClient.h"
	"include/player/PlayerClientOriginal.h"
	"include/player/PlayerLogin.h"
	"include/player/PlayerNC.h"
	"include/player/PlayerProps.h"
	"include/player/PlayerRC.h"
	"include/scripting/GS2ScriptManager.h"
	"include/scripting/IScriptEngine.h"
	"include/scripting/ScriptClass.h"
	"include/scripting/ScriptContainers.h"
	"include/scripting/ScriptSystem.h"
	"include/scripting/ScriptTypes.h"
	"include/scripting/Script.h"
	"include/scripting/gs1/GS1Commands.h"
	"include/scripting/gs1/GS1ErrorListener.h"
	"include/scripting/gs1/GS1Flags.h"
	"include/scripting/gs1/GS1Functions.h"
	"include/scripting/gs1/GS1MessageCodes.h"
	"include/scripting/gs1/GS1ToGS2.h"
	"include/scripting/gs1/GS1Variables.h"
	"include/scripting/gs1/GS1Visitor.h"
	"include/scripting/gs1/ScriptEngineGS1.h"
	"include/scripting/gs2/ScriptEngineGS2.h"
	"include/utilities/APSystem.h"
	"include/utilities/GhostMode.h"
	"include/utilities/CommandDispatcher.h"
	"include/utilities/CommonTypes.h"
	"include/utilities/Events.h"
	"include/utilities/Extents.h"
	"include/utilities/FilePermissions.h"
	"include/utilities/Log.h"
	"include/utilities/PropertySerializers.h"
	"include/utilities/Random.h"
	"include/utilities/ScriptCacheDes.h"
	"include/utilities/SecureLogin.h"
	"include/utilities/Settings.h"
	"include/utilities/StringUtils.h"
	"include/utilities/generator/IdGenerator.h"
	"include/utilities/generator/TimeoutGenerator.h"
	"include/utilities/manager/GuildManager.h"
	"include/utilities/manager/ITranslationManager.h"
	"include/utilities/manager/ResourceManager.h"
	"include/utilities/manager/TranslationManagerClassic.h"
	"include/utilities/manager/TranslationManagerModern.h"
	"include/utilities/std/generator.h"
	"include/utilities/std/inplace_vector.h"
	"include/utilities/std/views_concat.h"
	"src/Server.cpp"
	"src/addons/ServerAddonHost.cpp"
	"src/addons/ServerAddons.cpp"
	"src/Server.Init.cpp"
	"src/ServerList.cpp"
	"src/TriggerCommandHandlers.cpp"
	"src/UpdatePackage.cpp"
	"src/versions.txt"
	"src/animation/GameAni.cpp"
	"src/filesystem/File.cpp"
	"src/filesystem/FileSystem.cpp"
	"src/filesystem/watch/FileWatchOS_Linux.cpp"
	"src/filesystem/watch/FileWatchOS_OSX.cpp"
	"src/filesystem/watch/FileWatchOS_Poll.cpp"
	"src/filesystem/watch/FileWatchOS_Windows.cpp"
	"src/loader/LevelLoader.cpp"
	"src/loader/flatfile/FlatFileAccountLoader.cpp"
	"src/loader/flatfile/FlatFileNPCLoader.cpp"
	"src/level/Level.cpp"
	"src/level/LevelBaddy.cpp"
	"src/level/LevelBoardChange.cpp"
	"src/level/LevelItem.cpp"
	"src/level/LevelLink.cpp"
	"src/level/LevelSign.cpp"
	"src/level/LevelTerrain.cpp"
	"src/level/Map.cpp"
	"src/misc/UPNP.cpp"
	"src/misc/WordFilter.cpp"
	"src/npcserver/NPCServer.cpp"
	"src/npcserver/PlayerNPCServer.cpp"
	"src/object/NPC.cpp"
	"src/object/ShowImg.cpp"
	"src/object/Weapon.cpp"
	"src/player/LegacyPlayerProps.cpp"
	"src/player/Player.cpp"
	"src/player/PlayerClient.cpp"
	"src/player/PlayerClientOriginal.cpp"
	"src/player/PlayerExternalPlayers.cpp"
	"src/player/PlayerLogin.cpp"
	"src/player/PlayerNC.cpp"
	"src/player/PlayerProps.cpp"
	"src/player/PlayerRC.cpp"
	"src/player/PlayerRequestText.cpp"
	"src/player/packets/PlayerClientPackets.cpp"
	"src/player/packets/PlayerNCPackets.cpp"
	"src/player/packets/PlayerRCPackets.cpp"
	"src/scripting/GS2ScriptManager.cpp"
	"src/scripting/ScriptClass.cpp"
	"src/scripting/ScriptContainers.cpp"
	"src/scripting/ScriptSystem.cpp"
	"src/scripting/Script.cpp"
	"src/scripting/gs1/GS1Commands.cpp"
	"src/scripting/gs1/GS1Flags.cpp"
	"src/scripting/gs1/GS1Functions.cpp"
	"src/scripting/gs1/GS1MessageCodes.cpp"
	"src/scripting/gs1/GS1ToGS2.cpp"
	"src/scripting/gs1/GS1Variables.cpp"
	"src/scripting/gs1/GS1Visitor.cpp"
	"src/scripting/gs1/ScriptEngineGS1.cpp"
	"src/scripting/gs2/ScriptEngineGS2.cpp"
	"src/utilities/Events.cpp"
	"src/utilities/FilePermissions.cpp"
	"src/utilities/Log.cpp"
	"src/utilities/PropertySerializers.cpp"
	"src/utilities/ScriptCacheDes.cpp"
	"src/utilities/SecureLogin.cpp"
	"src/utilities/Settings.cpp"
	"src/utilities/StringUtils.cpp"
	"src/utilities/manager/GuildManager.cpp"
	"src/utilities/manager/TranslationManagerClassic.cpp"
	"src/utilities/manager/TranslationManagerModern.cpp"
)

# ----------------------------
# Seihai add-ons (server/include/addons/ServerAddon.h, docs/addons.md). Each is
# compiled in with its own option and run only when its server option is on.
option(GRAAL3D "Build the Graal 3D add-on (the Torque UDP side for 3.151 to 5.x clients)." ON)
# Seihai, 2026-11-27: GRAAL3D_MODULE builds the same add-on as its own module,
# seihai-graal3d (bin/addons/libseihai-graal3d.so, seihai-graal3d.dll), which a
# server built with GRAAL3D=OFF loads when `graal3d = true` (docs/addons.md).
option(GRAAL3D_MODULE "Build the Graal 3D add-on as the separate module seihai-graal3d." OFF)
set(GRAAL3D_SOURCES
		"include/graal3d/Graal3DAddon.h"
		"include/graal3d/Graal3DBigWorld.h"
		"include/graal3d/Graal3DLog.h"
		"include/graal3d/Graal3DCapabilities.h"
		"include/graal3d/Graal3DConnection.h"
		"include/graal3d/Graal3DMutation.h"
		"include/graal3d/Graal3DObjects.h"
		"include/graal3d/Graal3DProtocol.h"
		"include/graal3d/Graal3DService.h"
		"include/graal3d/Graal3DTge.h"
		"include/graal3d/TorqueBitStream.h"
		"src/graal3d/Graal3DAddon.cpp"
		"src/graal3d/Graal3DCapabilities.cpp"
		"src/graal3d/Graal3DConnection.cpp"
		"src/graal3d/Graal3DMutation.cpp"
		"src/graal3d/Graal3DObjects.cpp"
		"src/graal3d/Graal3DProtocol.cpp"
		"src/graal3d/Graal3DService.cpp"
		"src/graal3d/Graal3DTge.cpp"
		"src/graal3d/TorqueBitStream.cpp"
)
if(GRAAL3D)
	list(APPEND SOURCES ${GRAAL3D_SOURCES})
endif()

# ----------------------------
# Create the gserver target.
set(EXE_NAME "${PROJECT_NAME_LOWER}")
set(TARGET_NAME "lib${PROJECT_NAME_LOWER}")
add_library(${TARGET_NAME} STATIC)
set_target_properties(${TARGET_NAME} PROPERTIES DEBUG_POSTFIX ${CMAKE_DEBUG_POSTFIX})
target_link_directories(${TARGET_NAME} PUBLIC ${CMAKE_LIBRARY_OUTPUT_DIRECTORY})

# Add the sources.
target_sources(${TARGET_NAME} PRIVATE ${SOURCES})
target_sources(${TARGET_NAME} PUBLIC FILE_SET HEADERS BASE_DIRS "include" "${PROJECT_BINARY_DIR}/server/include")

if(GRAAL3D)
	target_compile_definitions(${TARGET_NAME} PUBLIC SEIHAI_ADDON_GRAAL3D)
endif()

# ----------------------------
# Configure our compiler options.
set_default_compiler_options(${TARGET_NAME} FALSE)

# ----------------------------
# Create the gserver executable target.
add_executable(${EXE_NAME})
set_target_properties(${EXE_NAME} PROPERTIES DEBUG_POSTFIX ${CMAKE_DEBUG_POSTFIX})
set_target_properties(${EXE_NAME} PROPERTIES MAP_IMPORTED_CONFIG_MINSIZEREL "MinSizeRel;Release;None")
set_target_properties(${EXE_NAME} PROPERTIES MAP_IMPORTED_CONFIG_RELWITHDEBINFO "RelWithDebInfo;MinSizeRel;Release;None")
target_sources(${EXE_NAME} PRIVATE "include/main.h" "src/main.cpp")
target_sources(${EXE_NAME} PUBLIC FILE_SET HEADERS BASE_DIRS "include" "${PROJECT_BINARY_DIR}/server/include")
set_default_compiler_options(${EXE_NAME} FALSE)
target_link_libraries(${EXE_NAME} PRIVATE ${TARGET_NAME})

# ----------------------------
# GNU Stacktrace support (requires an additional link library).
if(CMAKE_CXX_COMPILER_ID STREQUAL "GNU")
	if (CMAKE_CXX_COMPILER_VERSION VERSION_GREATER_EQUAL "14.0")
		target_link_libraries(${TARGET_NAME} PUBLIC stdc++exp)
	endif()
# Seihai: Clang on Linux uses GCC's libstdc++, whose <stacktrace> needs the same library
# (the sanitizer CI job builds with Clang, #87).
elseif(CMAKE_CXX_COMPILER_ID STREQUAL "Clang" AND CMAKE_SYSTEM_NAME STREQUAL "Linux")
	target_link_libraries(${TARGET_NAME} PUBLIC stdc++exp)
endif()

# ----------------------------
# Packet logging.
option(PACKET_LOGGING "Enable debug packet logging." OFF)
if(PACKET_LOGGING)
	target_compile_definitions(${TARGET_NAME} PUBLIC PACKETLOGGING)
endif()

# ----------------------------
# Dependency: gs2parser.
FetchContent_Declare(gs2parser
	GIT_REPOSITORY https://github.com/xtjoeytx/gs2-parser.git
	GIT_SHALLOW    OFF
	GIT_TAG        73e7ea8d6ed88112967547c5e6941bfa035fec6c		# main 2026-07-02
	# Seihai: a compile can name its lambdas function_<id>_<n> with the
	# server's compile count, as the official server does (CHANGES-SEIHAI.md).
	PATCH_COMMAND  ${CMAKE_COMMAND} -DPATCH=${CMAKE_CURRENT_SOURCE_DIR}/patches/gs2-parser-lambda-id.patch -P ${CMAKE_CURRENT_SOURCE_DIR}/patches/apply_patch.cmake
)
FetchContent_MakeAvailable(gs2parser)
target_link_libraries(${TARGET_NAME} PUBLIC gs2parser::gs2compiler)

# ----------------------------
# Dependency: zlib.
find_package(ZLIB MODULE REQUIRED)
target_link_libraries(${TARGET_NAME} PUBLIC ZLIB::ZLIB)

# ----------------------------
# Dependency: bzip2.
find_package(BZip2 REQUIRED)
target_link_libraries(${TARGET_NAME} PUBLIC BZip2::BZip2)

# ----------------------------
# Dependency: antlr4.
find_package(antlr4-runtime CONFIG REQUIRED)
find_package(antlr4-generator CONFIG REQUIRED)
target_include_directories(${TARGET_NAME} PUBLIC ${ANTLR4_INCLUDE_DIR})
target_link_directories(${TARGET_NAME} PUBLIC ${ANTLR4_LIBRARY_DIR})
target_link_libraries(${TARGET_NAME} PUBLIC antlr4_static Threads::Threads)
# Seihai: -DANTLR4_JAR_LOCATION=<jar> uses a local jar that matches the system
# antlr4 runtime (for example 4.10.1 on Ubuntu 24.04) instead of downloading 4.13.2.
if(NOT ANTLR4_JAR_LOCATION)
FetchContent_Declare(AntlrJar
	URL				https://www.antlr.org/download/antlr-4.13.2-complete.jar
	DOWNLOAD_DIR	"${FETCHCONTENT_BASE_DIR}/antlr-jar"
	DOWNLOAD_NAME	"antlr.jar"
	DOWNLOAD_NO_EXTRACT TRUE
)
FetchContent_MakeAvailable(AntlrJar)
set(ANTLR4_JAR_LOCATION "${FETCHCONTENT_BASE_DIR}/antlr-jar/antlr.jar")
endif()

# ----------------------------
# Dependency: libsodium (Seihai: X25519, Ed25519, SHA-256, HMAC and ChaCha20-Poly1305
# for the SEI00001 secure login, server/src/utilities/SecureLogin.cpp).
# vcpkg ships it as unofficial-sodium; elsewhere use the system library, static first
# (the tests link with -static).
find_package(unofficial-sodium CONFIG QUIET)
if(unofficial-sodium_FOUND)
	target_link_libraries(${TARGET_NAME} PUBLIC unofficial-sodium::sodium)
else()
	# Seihai: a vcpkg build with default features off (-DVCPKG_MANIFEST_NO_DEFAULT_FEATURES=ON) leaves libsodium out
	# of vcpkg; then Homebrew's libsodium is found too, so a Mac without autotools can build.
	find_path(SODIUM_INCLUDE_DIR sodium.h HINTS /opt/homebrew/include /usr/local/include REQUIRED)
	find_library(SODIUM_LIBRARY NAMES libsodium.a sodium HINTS /opt/homebrew/lib /usr/local/lib REQUIRED)
	target_include_directories(${TARGET_NAME} PUBLIC "${SODIUM_INCLUDE_DIR}")
	target_link_libraries(${TARGET_NAME} PUBLIC "${SODIUM_LIBRARY}")
endif()

# ----------------------------
# Dependency: miniupnpc.
option(UPNP "Enable UPNP support." ON)
if(UPNP)
	find_package(miniupnpc CONFIG REQUIRED)
	target_compile_definitions(${TARGET_NAME} PUBLIC ENABLE_UPNP)
	target_link_libraries(${TARGET_NAME} PUBLIC miniupnpc::miniupnpc miniupnpc::miniupnpc-private)
endif()

# ----------------------------
# Dependency: gs2lib.
FetchContent_Declare(gs2lib
	# Seihai: our mirror, branch seihai (upstream 9bc1a0f, the commit GServer-v2
	# beta4 f98c1d5 pins, + the 3.153 token + the 5.12 gen-5 step rule
	# + the 2026-11-06 packet names, with upstream's own 2026-11-06 and
	# 2026-11-20 names kept as aliases of ours, + the 5.007 label for 5.00r7,
	# + the Mac PowerPC 4.04r2, 4.20r6 and 5.12 version ids, + the 5.24 version
	# id G3D15010, seihai-gs2lib #18, + version ids for the 13 catalogue game
	# tokens it lacked and G3D27076 renamed CLVER_4_102_MAC, seihai-gs2lib #19,
	# + the bounds and socket fixes of seihai-gs2lib #22 to #26 and #30, + the
	# gen-5 compressed-step round-down for every client, seihai-gs2lib #38, + the
	# 6.1.1.3 version id GNP1905C, seihai-gs2lib #40, + the pre-2026-11-20
	# CEncryption names over upstream's new interface). Upstream 6dd10ff took our
	# poll-based socket wait itself.
	GIT_REPOSITORY https://github.com/squirelworks/seihai-gs2lib.git
	GIT_TAG        2a05291243c38502ddd62a1ff7ca16a290a296ec
)
FetchContent_MakeAvailable(gs2lib)
# Build-only locator for release identity checks; never shipped in an archive.
file(WRITE "${CMAKE_BINARY_DIR}/gs2lib-source-dir.txt" "${gs2lib_SOURCE_DIR}\n")
# Seihai, 2026-11-27: gs2lib sets the static C++ runtime (/MT) for itself; build it
# with ours, which follows the vcpkg triplet (CMakeLists.txt), so a /MD server and
# the /MD Graal 3D module link one runtime.
if(MSVC)
	set_target_properties(gs2lib PROPERTIES MSVC_RUNTIME_LIBRARY "${CMAKE_MSVC_RUNTIME_LIBRARY}")
endif()
add_dependencies(${TARGET_NAME} gs2lib)
target_include_directories(${TARGET_NAME} PUBLIC "${gs2lib_SOURCE_DIR}/include")
target_link_libraries(${TARGET_NAME} PUBLIC gs2lib)

# ----------------------------
# Seihai: the Graal 3D add-on as its own module (option GRAAL3D_MODULE). It is
# compiled from the same sources as the built-in add-on, reaches the server only
# through addons/AddonHost.h, and carries its own copy of gs2lib and zlib. Its
# version is addons/graal3d/VERSION; it is released under graal3d-v<version> tags.
if(GRAAL3D_MODULE)
	file(STRINGS "${CMAKE_SOURCE_DIR}/addons/graal3d/VERSION" GRAAL3D_MODULE_VERSION LIMIT_COUNT 1)
	set(GRAAL3D_BUILT_FROM "unknown")
	find_package(Git QUIET)
	if(GIT_FOUND)
		execute_process(COMMAND ${GIT_EXECUTABLE} rev-parse --short=8 HEAD WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
						OUTPUT_VARIABLE GRAAL3D_BUILT_FROM OUTPUT_STRIP_TRAILING_WHITESPACE ERROR_QUIET)
		if(NOT GRAAL3D_BUILT_FROM)
			set(GRAAL3D_BUILT_FROM "unknown")
		endif()
	endif()
	set_target_properties(gs2lib PROPERTIES POSITION_INDEPENDENT_CODE ON)
	add_library(seihai-graal3d MODULE ${GRAAL3D_SOURCES} "src/graal3d/Graal3DModule.cpp" "src/utilities/StringUtils.cpp")
	target_include_directories(seihai-graal3d PRIVATE "include" "${PROJECT_BINARY_DIR}/server/include" "${gs2lib_SOURCE_DIR}/include")
	target_compile_definitions(seihai-graal3d PRIVATE
		SEIHAI_GRAAL3D_MODULE_VERSION="${GRAAL3D_MODULE_VERSION}"
		SEIHAI_GRAAL3D_BUILT_FROM="${GRAAL3D_BUILT_FROM}")
	add_dependencies(seihai-graal3d gs2lib)
	find_package(ZLIB MODULE REQUIRED)
	target_link_libraries(seihai-graal3d PRIVATE gs2lib ZLIB::ZLIB)
	if(WIN32)
		target_link_libraries(seihai-graal3d PRIVATE ws2_32)
	endif()
	set_default_compiler_options(seihai-graal3d FALSE)
	set_target_properties(seihai-graal3d PROPERTIES
		CXX_VISIBILITY_PRESET hidden
		VISIBILITY_INLINES_HIDDEN ON
		POSITION_INDEPENDENT_CODE ON
		LIBRARY_OUTPUT_DIRECTORY "${CMAKE_SOURCE_DIR}/bin/addons"
		RUNTIME_OUTPUT_DIRECTORY "${CMAKE_SOURCE_DIR}/bin/addons"
		DEBUG_POSTFIX "")
	if(WIN32)
		set_target_properties(seihai-graal3d PROPERTIES PREFIX "")
	endif()
	# A CMake MODULE is "<name>.so" on macOS; the server looks for libseihai-graal3d.dylib.
	if(APPLE)
		set_target_properties(seihai-graal3d PROPERTIES SUFFIX ".dylib")
	endif()
	# Keep the module's own gs2lib and libstdc++ symbols to itself.
	# (A sanitizer build leaves the sanitizer runtime to the program, so no --no-undefined there.)
	if(CMAKE_SYSTEM_NAME STREQUAL "Linux")
		target_link_options(seihai-graal3d PRIVATE "-Wl,--exclude-libs,ALL" "-Wl,--version-script=${CMAKE_CURRENT_SOURCE_DIR}/src/graal3d/Graal3DModule.map")
		set_property(TARGET seihai-graal3d APPEND PROPERTY LINK_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/graal3d/Graal3DModule.map")
		if(NOT SANITIZE)
			target_link_options(seihai-graal3d PRIVATE "-Wl,--no-undefined")
		endif()
	endif()
	message(STATUS "Graal 3D module seihai-graal3d ${GRAAL3D_MODULE_VERSION} (from ${GRAAL3D_BUILT_FROM})")
endif()

# ----------------------------
# Dependency: libtomcrypt (vcpkg). libtommath comes with it.
# The script-cache DES stays in utilities/ScriptCacheDes; this library is the
# MD5, SHA256 and base64 the GS1 functions and the classic translator use.
find_path(LIBTOMCRYPT_INCLUDE_DIRS "tomcrypt.h" REQUIRED)
find_library(LIBTOMCRYPT_LIBRARIES NAMES tomcrypt REQUIRED)
find_library(LIBTOMMATH_LIBRARIES NAMES tommath REQUIRED)
target_include_directories(${TARGET_NAME} PUBLIC ${LIBTOMCRYPT_INCLUDE_DIRS})
target_link_libraries(${TARGET_NAME} PUBLIC ${LIBTOMCRYPT_LIBRARIES} ${LIBTOMMATH_LIBRARIES})

# ----------------------------
# Dependency: ztd.idk.
# : Patched to force ztd.blocks as STATIC.
set(_ztd_idk_patch "${CMAKE_CURRENT_BINARY_DIR}/patch_ztd_idk.cmake")
file(WRITE "${_ztd_idk_patch}"
	"file(READ \"CMakeLists.txt\" _cmakeStatic)\n"
	"string(REPLACE \"add_library(ztd.blocks SHARED\" \"add_library(ztd.blocks STATIC\" _cmakeStatic \"\${_cmakeStatic}\")\n"
	"file(WRITE \"CMakeLists.txt\" \"\${_cmakeStatic}\")\n"
	)
FetchContent_Declare(ztd.idk
	GIT_REPOSITORY https://github.com/soasis/idk.git
	GIT_SHALLOW    ON
	GIT_TAG        main
	PATCH_COMMAND  ${CMAKE_COMMAND} -P "${_ztd_idk_patch}"
	EXCLUDE_FROM_ALL
)
FetchContent_MakeAvailable(ztd.idk)

# ----------------------------
# Dependency: ztd.text.
FetchContent_Declare(ztd.text
	GIT_REPOSITORY https://github.com/soasis/text.git
	GIT_SHALLOW    ON
	GIT_TAG        main
	EXCLUDE_FROM_ALL
)
FetchContent_MakeAvailable(ztd.text)
target_include_directories(ztd.blocks PUBLIC "${ztd.idk_SOURCE_DIR}/source/include/") # Fix broken cmake configuration in ztd.idk.
target_link_libraries(${TARGET_NAME} PUBLIC ztd::text)

# ----------------------------
# Generate grammar.
antlr4_generate(GS1Lexer "${CMAKE_CURRENT_SOURCE_DIR}/src/scripting/gs1/grammar/GS1Lexer.g4" LEXER
	FALSE						# 4: Generate listener
	FALSE						# 5: Generate visitor
	"preagonal::gs1::grammar"	# 6: Namespace
)
message("${CMAKE_CURRENT_SOURCE_DIR}/src/scripting/gs1/GS1Parser.g4")
antlr4_generate(GS1Parser "${CMAKE_CURRENT_SOURCE_DIR}/src/scripting/gs1/grammar/GS1Parser.g4" PARSER
	FALSE						# 4: Generate listener
	TRUE						# 5: Generate visitor
	"preagonal::gs1::grammar"	# 6: Namespace
	"${ANTLR4_TOKEN_FILES_GS1Lexer}"		# 7: Dependency - Token files
	"${ANTLR4_TOKEN_DIRECTORY_GS1Lexer}"	# 8: Location of grammars - Token directory
)
target_include_directories(${TARGET_NAME} PUBLIC ${ANTLR4_INCLUDE_DIR_GS1Lexer} ${ANTLR4_INCLUDE_DIR_GS1Parser})
target_sources(${TARGET_NAME} PRIVATE ${ANTLR4_SRC_FILES_GS1Lexer} ${ANTLR4_SRC_FILES_GS1Parser})

# ----------------------------
# Windows libraries.
if(WIN32)
	target_link_libraries(${TARGET_NAME} PUBLIC ws2_32 wsock32 iphlpapi)
endif()

# ----------------------------
# macOS specific settings
if(APPLE)
	# Enable ARC (automatic reference counting) for OS X build
	set_property(
		TARGET ${TARGET_NAME} APPEND_STRING PROPERTY COMPILE_FLAGS "-fobjc-arc"
	)
endif()

# ----------------------------
# Windows and MinGW specific settings
if(WIN32)
	if(MINGW)
		# Generate version header from the above
		configure_file(
			${PROJECT_SOURCE_DIR}/server/include/windresrc.h.in
			${PROJECT_BINARY_DIR}/windresrc.h
		)
		configure_file(
			${PROJECT_SOURCE_DIR}/my.rc.in
			${PROJECT_BINARY_DIR}/main.rc
		)
		file(COPY
			${PROJECT_SOURCE_DIR}/gs2emu.ico
			DESTINATION
			${PROJECT_BINARY_DIR}/
		)
		target_sources(${EXE_NAME}
			PRIVATE
			${PROJECT_BINARY_DIR}/windresrc.h
			${PROJECT_BINARY_DIR}/main.rc
		)

		set(CMAKE_RC_COMPILER_INIT windres)

		ENABLE_LANGUAGE(RC)
		SET(CMAKE_RC_COMPILE_OBJECT "<CMAKE_RC_COMPILER> <FLAGS> -O coff <DEFINES> -i <SOURCE> -o <OBJECT>")
	endif()

	if(MSVC)
		set_target_properties(${EXE_NAME} PROPERTIES LINK_FLAGS_DEBUG "/SUBSYSTEM:CONSOLE")
		set_target_properties(${EXE_NAME} PROPERTIES COMPILE_DEFINITIONS_DEBUG "_CONSOLE")
		set_target_properties(${EXE_NAME} PROPERTIES LINK_FLAGS_RELWITHDEBINFO "/SUBSYSTEM:CONSOLE")
		set_target_properties(${EXE_NAME} PROPERTIES COMPILE_DEFINITIONS_RELWITHDEBINFO "_CONSOLE")
		set_target_properties(${EXE_NAME} PROPERTIES LINK_FLAGS_RELEASE "/SUBSYSTEM:CONSOLE")
		set_target_properties(${EXE_NAME} PROPERTIES LINK_FLAGS_MINSIZEREL "/SUBSYSTEM:CONSOLE")
		set_target_properties(${EXE_NAME} PROPERTIES VS_DEBUGGER_WORKING_DIRECTORY "${PROJECT_SOURCE_DIR}/bin")
	endif()
endif()

# ----------------------------
# More MinGW
if (MINGW)
	# Erase the INTERFACE_LINK_LIBRARIES from the miniupnpc::miniupnpc-private target.
	# They are linked normally and the cmake configuration for miniupnpc causes bad compiler flags.
	if(UPNP)
		set_target_properties(miniupnpc::miniupnpc-private PROPERTIES INTERFACE_LINK_LIBRARIES "")
	endif()

	target_link_options(${TARGET_NAME} PRIVATE -static -fstack-protector)
	target_link_libraries(${TARGET_NAME} PRIVATE -static-libgcc)
	target_link_options(${EXE_NAME} PRIVATE -static -fstack-protector)
	target_link_libraries(${EXE_NAME} PRIVATE -static-libgcc)

	install(CODE "set(MY_EXE \"${CMAKE_RUNTIME_OUTPUT_DIRECTORY}/${EXE_NAME}.exe\")")

	# Transfer the value of ${MY_DEPENDENCY_PATHS} into the install script
	install(CODE "set(MY_DEPENDENCY_PATHS \"${CMAKE_FIND_DLL_PATH}\")")
	install(CODE [[
		set(CMAKE_GET_RUNTIME_DEPENDENCIES_PLATFORM "windows+pe")
		set(CMAKE_GET_RUNTIME_DEPENDENCIES_TOOL "objdump")
		set(CMAKE_GET_RUNTIME_DEPENDENCIES_COMMAND "./objdump_unix2dos.sh")

		write_file("./objdump_unix2dos.sh" "${CMAKE_OBJDUMP} $@ | unix2dos")
		file(CHMOD "./objdump_unix2dos.sh" PERMISSIONS OWNER_READ OWNER_WRITE OWNER_EXECUTE)

		function(install_library_with_deps LIBRARY)
			message("Getting dependencies for ${LIBRARY}")

			file(INSTALL
				DESTINATION "${CMAKE_INSTALL_PREFIX}/"
				TYPE SHARED_LIBRARY
				FOLLOW_SYMLINK_CHAIN
				FILES "${LIBRARY}"
			)
			file(GET_RUNTIME_DEPENDENCIES
				LIBRARIES ${LIBRARY}
				RESOLVED_DEPENDENCIES_VAR RESOLVED_DEPS
				UNRESOLVED_DEPENDENCIES_VAR UNRESOLVED_DEPS
				DIRECTORIES ${MY_DEPENDENCY_PATHS}
			)
			foreach(FILE ${RESOLVED_DEPS})
				if(NOT IS_SYMLINK ${FILE})
					install_library_with_deps(${FILE})
				else()
					message( "Symlink ${LIBRARY}: ${FILE}")
				endif()
			endforeach()
			foreach(FILE ${UNRESOLVED_DEPS})
				message( "Unresolved from ${LIBRARY}: ${FILE}")
			endforeach()
		endfunction()
		message("Getting dependencies for ${MY_EXE}")
		file(GET_RUNTIME_DEPENDENCIES
			EXECUTABLES ${MY_EXE}
			RESOLVED_DEPENDENCIES_VAR RESOLVED_DEPS
			UNRESOLVED_DEPENDENCIES_VAR UNRESOLVED_DEPS
			DIRECTORIES ${MY_DEPENDENCY_PATHS}
		)
		foreach(FILE ${RESOLVED_DEPS})
			install_library_with_deps(${FILE})
		endforeach()
		foreach(FILE ${UNRESOLVED_DEPS})
			message( "Unresolved: ${FILE}")
		endforeach()
	]])
endif()

# ----------------------------
# Tests

if (TESTS OR FUZZ_HANDLERS OR REPLAY_HANDLERS)
	set(APP_LIBRARY_NAME_TESTREF "${TARGET_NAME}" PARENT_SCOPE)
endif()

# ----------------------------
# Install

set(INSTALL_DEST .)
install(TARGETS ${EXE_NAME} RUNTIME DESTINATION ${INSTALL_DEST})
