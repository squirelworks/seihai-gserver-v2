#!/bin/sh
# Modified by the Seihai project, 2026-12-04: preserve command argument boundaries.
set -e

if [[ "${USE_ENV}" == "true" ]]; then
	TMPDIR="/gserver/servers/${SERVER}"

	if [ `find ${TMPDIR} -prune -empty 2>/dev/null` ]; then
		echo "Directory empty, copying over default files"
		cp -fr /gserver/servers/default/* ${TMPDIR}/
	fi
fi

if [ "$#" -eq 0 ]; then
	exec /gserver/gs2emu
	echo "done"
else
	exec "$@"
fi
