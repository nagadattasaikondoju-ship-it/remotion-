#!/usr/bin/env bash
# Call the self-hosted OpenMotion MCP (Streamable HTTP) from the shell.
#   bash tools/openmotion-local/mcp.sh tools                      list tools
#   bash tools/openmotion-local/mcp.sh call <tool> '<json args>'  call a tool
#   bash tools/openmotion-local/mcp.sh read <resource-uri>        read a resource (e.g. openmotion://workflow/recreate/start)
set -euo pipefail; HERE=$(cd "$(dirname "$0")" && pwd); . "$HERE/data/secrets"; U=http://127.0.0.1:4173/mcp
H=(-H "Authorization: Bearer $DEV_PAT" -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream")
SID=$(curl -s -D - -o /dev/null -X POST $U "${H[@]}" -d '{"jsonrpc":"2.0","id":0,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"claude-shell","version":"1"}}}' | awk 'tolower($1)=="mcp-session-id:"{print $2}' | tr -d '\r')
curl -s -X POST $U "${H[@]}" -H "Mcp-Session-Id: $SID" -d '{"jsonrpc":"2.0","method":"notifications/initialized"}' >/dev/null
case "$1" in
  tools) B='{"jsonrpc":"2.0","id":1,"method":"tools/list"}' ;;
  call)  B=$(python3 -c 'import json,sys; print(json.dumps({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":sys.argv[1],"arguments":json.loads(sys.argv[2] if len(sys.argv)>2 else "{}")}}))' "$2" "${3:-{\}}") ;;
  read)  B=$(python3 -c 'import json,sys; print(json.dumps({"jsonrpc":"2.0","id":1,"method":"resources/read","params":{"uri":sys.argv[1]}}))' "$2") ;;
esac
curl -s -X POST $U "${H[@]}" -H "Mcp-Session-Id: $SID" -d "$B" | sed -n 's/^data: //p;/^{/p'
