#!/bin/bash
# Release gate (Stage 5 play: hooks as approval gates).
# Blocks any bash command that publishes/releases unless the session
# carries RELEASE_APPROVAL naming the release. Exit 2 = block.
# Limitation (per playbook): checks Bash commands only; MCP release
# tools need their own gate.
shopt -s nocasematch
if ! cmd=$(jq -er '.tool_input.command' 2>/dev/null); then
  echo "production-gate: could not read tool_input.command (jq missing or malformed input); failing closed." >&2
  exit 2
fi
targets=(
  "poetry publish"
  "twine upload"
  "gh release create"
  "gh workflow run release"
  "npm publish"
  "docker push"
)
for pat in "${targets[@]}"; do
  if [[ "$cmd" =~ $pat ]]; then
    if [ -z "$RELEASE_APPROVAL" ]; then
      echo "BLOCKED (release gate): this command publishes/releases. Route: PR + CI green, explicit maintainer approval naming the release, then set RELEASE_APPROVAL in the session (or a maintainer runs the release workflow). Governor: intent.md SEC-004." >&2
      exit 2
    fi
    echo "production-gate: RELEASE_APPROVAL present; allowing release-shaped command." >&2
    exit 0
  fi
done
exit 0
