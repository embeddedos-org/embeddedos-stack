Signed: av_grogu (worker output - leads until checked)

# AI & intelligence - present-state research, 2026-11-24

Read-only run. Nothing was written to GitHub; no clone was modified
(`git status --porcelain` empty in eai, eni, eosllm, eosim, evera, eos, ebuild,
eapps, eipc, eostudio after the run - Verified). Builds and probes ran out of
tree under the session scratchpad.

Evidence labels: **Verified** = command run, output read. **Observed** = read in
the file. **Inferred** / **Assumed** / **Unknown** as in the project rules.

Local heads (all detached at default-branch head): eai c7caec9, eni dd55b9f,
eosllm bfdf493, eosim f429212, evera 669dfed, eos 1132ad8, ebuild a5e2a9d,
eapps 7ca50bb, eipc 02085e1, eostudio afb31e2, eflow d53fd53.

---

## PART A - present-state table (from code)

| Planned piece | State | Anchor and what it really does |
|---|---|---|
| Kernel inference service | **ABSENT** in eos; userland daemon only in eosllm | eos: word grep `inference\|tensor\|npu\|accelerator` over tracked `*.c/*.h` hits only sim banners and comments (below). `eos/docs/architecture.md:488-491` says the same. eosllm has a userland HTTP daemon, `eosllm/tools/eosllm-server/main.c:514,518,545` (`GET /healthz`, `GET /caps`, `POST /generate`); `eosllm/docs/track1/inference-service.md:3` is "Design sketch". |
| eos AI bridge (`layers/ai`) | **STUB** | `eos/layers/ai/src/eos_ai.c:85-96`: `(void)confidence; return EOS_AI_OK;` (nothing sent). `:98-110` discards args, returns OK. `:114-123` `buf[0] = '\0'; return EOS_AI_OK;`. Not referenced by the root `CMakeLists.txt` (grep `eos_ai` over CMake files hits only `layers/ai/CMakeLists.txt`) and no test references it (grep `eos_ai` in `tests/` empty). |
| Accelerator HAL | **STUB/partial** in eAI; **ABSENT** in eos | eAI `platform/include/eai/hal_accel.h:24-28` is a 3-pointer vtable with no implementation: grep `hal_accel\|eai_hal_accel` over `*.c`/CMake matches nothing outside `llms-full.txt`. eAI `accel/` backend registry is real (`accel/src/accel.c`, dispatch at `:103`). CPU backend real for 6 float ops (next row). `accel/src/backend_qnn.c:26-36` and `backend_vulkan.c:29,35`: `return EAI_ERR_NOT_IMPLEMENTED;` and compiled only under `EAI_ACCEL_QNN`/`_VULKAN` (default OFF, `CMakeLists.txt:35-37`). eos: none; design sketch only (`eos/docs/track1/accelerator-hal-profiles.md`). |
| eAI inference (operators) | **EXISTS, float32 only** | `eai/accel/src/backend_cpu.c:95-162` executes MATMUL, RELU, SOFTMAX, LAYERNORM, ADD, MUL on float32 with known-answer tests (`tests/test_accel.c:72-112`, `tests/test_accel_backend.c:227-444`). No conv kernel, no int8 kernel: grep `int8\|INT8\|quantiz\|cmsis\|conv2d\|fully_connected\|dense` finds only the enum values (`accel/include/eai/accel.h:21,55`) and `dtype_size` (`accel/src/tensor.c:14`). `eai_tensor_t` (`accel.h:33-41`) has no scale/zero-point fields. |
| eAI runtime contract | **EXISTS as header; only backing implementation is named "stub"** | `eai/common/include/eai/runtime_contract.h:53-67` (`eai_runtime_ops_t`: init/load_model/infer/unload/shutdown + training hooks). I/O is text: `eai_inference_output_t.text[4096]` (`:18-24`); no tensor in or out. ONNX and TFLite runtime types both map to the stub (`min/src/runtime.c:486-492`). Stub returns a constant when no model parses: `min/src/runtime.c:424-431` `"[stub] inference result for input"`, `confidence = 0.95f`, `tokens_used = 12`. Inside the same file there IS a real float dense-MLP loader and forward pass for a private "EAIM" format (`runtime.c:151-270`, `:275-303`), fed by hashing prompt bytes into a float vector (`:383-391`). |
| Tests that execute a model (eAI) | **ABSENT** | grep `EAIM\|class=\|\[stub\]` in `eai/tests/*.c`: no hit. The only `eai_min_runtime_infer` call (`tests/test_min.c:257`) exercises the stub fallback after a garbage file and checks only `st == EAI_OK`. The accel graph and the runtime contract are not connected: no `eai_runtime_ops_t` implementation calls `eai_accel_*` (grep `eai_accel_cpu_ops\|eai_runtime_.*ops` over non-test `*.c`). ONNX graph build: `formats/src/onnx_loader.c:131-137` `return EAI_ERR_NOT_IMPLEMENTED;`. |
| Signed models + capability-scoped inference | **ABSENT** (integrity field only) | eAI `common/include/eai/manifest.h:57` has `hash[72]` but `eai_manifest_validate` (`common/src/manifest.c:55-70`) checks only name/version; grep `hash` in `min/src/runtime.c`, `framework/src/runtime_manager.c`, `common/src/runtime_contract.c` finds no check at load. `framework/src/supply_chain.c:91-107` sets `integrity_verified = true` without hashing anything. `framework/src/secure_boot.c:36` emits `#warning "eAI secure_boot.c is the DEVELOPMENT STUB..."` (Verified in build log). eosllm verifies a SHA-256 trailer (`src/format/eosm/eosm.c:349`) = integrity, not a signature; grep `signature\|ed25519` in `include/eosllm/eosllm.h` empty. Capability manifest is a spec: `eosllm/docs/track1/capability-manifest.md:3` "format specification". |
| Zero-copy tensor IPC | **STUB/partial** | Descriptor wire format is real and tested: `eipc/protocol/tensor.go:106,191,242`, `protocol/tensor_registry.go:51`, `core/tensor_message.go:32,46` (+ `_test.go` files). Transport is not shared memory: `eipc/transport/shm/shm.go:32-36` "process-local implementation ... see shm_linux.go, shm_windows.go" - those files do not exist (only `shm.go`, `shm_test.go` tracked); buffer is a Go slice and both paths copy (`shm.go:98`, `:125`, `:145`, `:150`). grep `mmap\|memfd` matches only that comment. |
| `ebuild quantize` | **STUB (honest, fail-closed)** | `ebuild/ebuild/cli/commands.py:3245-3288`: validates args, prints a plan, then `log.warning("Backend kernels not yet implemented; nothing was written.")` and `raise SystemExit(2)`. 11 tests in `tests/unit/test_quantize_command.py` pin that behaviour (e.g. `:84 test_skeleton_never_silently_noops`). |
| EoSim sim-to-real | **ABSENT** | `git grep -i -E "sim[-_ ]?(to|2)[-_ ]?real|domain[-_ ]random" -- '*.py'` empty; only doc hit is `docs/hil-guide.md:3`. A `hil` CLI group exists (`eosim/cli`, commands connect/detect/flash/monitor) - not read in depth. |
| eNI neural models | **EXISTS (float MLP); int8/CNN/LSTM not compiled** | Built + tested: `eni/common/src/nn.c:47,100` (float dense, gated by `ENI_BUILD_NN`, `common/CMakeLists.txt` `if(ENI_BUILD_NN)`; `tests/test_nn.c`, `test_nn_extended.c`). Present but in no CMakeLists and no test: `common/nn/src/quantized.c` (`eni_quant_linear` `:28-73`, `eni_quant_conv1d` `:75-147`), `cnn_decoder.c`, `lstm.c`, `onnx_loader.c`, `online_learning.c` (`git grep "eni_quant_linear\|common/nn\|nn/src"` over CMake/tests/py: no hit). |
| AI permission manifests in eApps | **EXISTS (declare + validate); enforcement ABSENT** | `eapps/schemas/ai-capabilities.registry.json` (fail-closed vocabulary), validator `eapps/scripts/validate_apps.py:138-152`, tests `eapps/tests/test_app_metadata.py:137-144`; 3 `ai_capabilities` occurrences in `data/apps.json`. No runtime/installer consumer: `git grep -i ai_capabilities -- '*.c' '*.h' '*.ts' '*.js' '*.go'` empty. |

### Mismatches to flag

1. **eos sim prints fabricated AI results.** `eos/sim/qemu_arm64/eos_entry.c:433-441`
   is nine `uart_puts` constants including `"NPU coprocessor: READY"`,
   `"Model: EoS-Nano-1B INT8 quantized (4.2 MB)"`, `"Inference latency: 12ms"`,
   `"eAI inference: PASS"`. Same shape in `sim/rpi4/eos_entry_rpi4.c:322-328`,
   `sim/stm32mp1/eos_entry_stm32mp1.c:343-350` and `..._qemu.c:343-350`, plus
   TC-12 "eosllm inference pipeline". No inference runs. `docs/architecture.md:471`
   says "The only AI code in eos is `layers/ai/`" and line 500 calls `sim/`
   "target entry stubs"; it does not mention that those stubs print PASS for
   inference. Observed. (Does any CI job grep these banners as a pass
   condition? Unknown - not checked.)
2. **architecture.md matches the code otherwise.** Its §8.4 description of
   `eos_ai.c` (lines 469-487) and the planned items (604-621) agree with what
   I read. Observed.
3. **eAI CPU backend claims every op and silently skips the ones it lacks.**
   `backend_cpu.c:19-24` `/* CPU can handle all operations */ return (op != NULL);`
   and `:155-157` `default: EAI_LOG_WARN(...); break;` then `return EAI_OK`.
   Verified with an out-of-tree probe: CONV2D dispatch returned status 0 and
   left the output sentinel untouched
   (`CONV2D dispatch status=0 (EAI_OK=0) out[0]=-777.0`).
4. **eAI CPU backend ignores dtype - memory-safety defect.** `backend_cpu.c:110`
   casts `data` to `float *` whatever `tensor.dtype` is. Verified under ASan
   with three 2x2 `EAI_DTYPE_INT8` tensors and one MATMUL op:
   `ERROR: AddressSanitizer: heap-buffer-overflow ... READ of size 4 ...
   #0 cpu_matmul_f32 backend_cpu.c:41  #1 cpu_execute backend_cpu.c:110
   #2 eai_accel_dispatch accel.c:103 ... 0 bytes after 4-byte region`.
   Also Observed: no bounds check on `input_indices`/`output_indices` against
   `tensor_count` (`:106-108` etc.) and no shape check before matmul.
   This is a public API (`eai_accel_dispatch`). Treat as a security-relevant
   finding; whether it goes through eAI `SECURITY.md` private reporting or a
   public issue is the owner's call.
5. **eNI quantize tool and loader disagree on the file magic.**
   `eni/tools/quantize_model.py:14` `MODEL_MAGIC = 0x454E4931` ("ENI1"),
   pinned by `tests/unit/test_quantize_model.py:73,87`; the C loader wants
   `ENI_NN_MAGIC 0x454E4E31` ("ENN1") at `common/include/eni/nn.h:17` and
   rejects anything else (`common/src/nn.c:55`). The loader also discards the
   version field (`nn.c:57-59` `(void)version;`), so even with matching magic a
   version-2 (int8) file would be parsed as float. Observed; not executed
   end-to-end (Inferred that tool output cannot be loaded).
6. **eosllm `server.json` advertises an MCP remote that is not an MCP server.**
   `eosllm/server.json` `"remotes":[{"type":"sse","url":"http://127.0.0.1:7777/"}]`;
   the daemon routes only `/healthz`, `/caps`, `/generate`
   (`tools/eosllm-server/main.c:514-545`); grep `jsonrpc\|tools/list` over
   eosllm `*.c/*.h/*.py` is empty. Observed.
7. **eAI repo instructions vs build.** eAI `CLAUDE.md` gives
   `cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug` then `ctest`; tests are
   `option(EAI_BUILD_TESTS ... OFF)` (`CMakeLists.txt:16`, gated at `:108`), so
   that sequence would find no tests. Inferred (I ran only the
   `-DEAI_BUILD_TESTS=ON` form).

### MCP servers (agent fabric)

Greps: `grep -il "\bmcp\b|mcp_|_mcp|fastmcp|modelcontextprotocol"` over tracked
`json/py/ts/toml/js/go/c/h/yaml` (docs and llms files excluded) in eai, eni,
eosllm, eosim, eostudio, evera, eos, ebuild, eapps, eipc, eflow; plus
`find -iname '*mcp*'` and `find -name server.json` across all 24 dirs.

| Server | Transport | Tools | server.json | Tests | API contract underneath |
|---|---|---|---|---|---|
| **eosim** `eosim/eosim/mcp/server.py`, `tools.py` (`python -m eosim.mcp`) | stdio, newline JSON-RPC 2.0 (`server.py:2-10`) | 8: `list_platforms`, `sim_launch`, `sim_build`, `sim_flash`, `sim_status`, `console_tail`, `gpio_poke`, `net_capture` (`tools.py:889-939`) | yes, `packages[0].transport.type = stdio`, v3.1.0 | yes: `tests/unit/test_mcp_server.py` (51 `def test`), `test_mcp_conformance_2026_07_28.py` (6). Not run by me. | Partial. `list_platforms` uses `eosim.core.registry` (`tools.py:45`), same data as `GET /api/v1/platforms` (`api/routes.py:66`). `sim_launch` shells to the CLI `eosim run` (`tools.py:183-190`). `sim_build` calls `integrations.eos_runner` (`tools.py:249`). **No HTTP route or CLI command found for** `sim_flash`, `sim_status`, `console_tail`, `gpio_poke`, `net_capture`: grep `gpio\|console\|pcap\|capture\|flash` in `eosim/api/routes.py` empty, and CLI has `hil flash` only (hardware). Those five are implemented inside `tools.py` itself. |
| **eflow** `eflow/eflow/mcp_server.py`, `mcp_tools.py` | stdio JSON-RPC 2.0 (`mcp_server.py:2-14`) | 1: `eflow_validate` (`mcp_tools.py:28`) | yes, but no `packages`/`remotes` block (name, description, version, repository only) | yes: `tests/test_mcp_server.py` (10), `tests/test_mcp_tools.py` (5). Not run. | Yes: wraps `eflow.cli.validate_document` (`mcp_tools.py:25`). |
| **eosllm** | none (HTTP/SSE daemon, not MCP) | 0 | yes (claims `remotes` type `sse`) - see mismatch 6 | `.github/workflows/server-json.yml` validates the file | n/a |
| eai, eni, eos, ebuild, eapps, eipc, eostudio | - | - | none | - | No MCP server (grep empty; ebuild hits are two example YAMLs). |
| evera | - | - | none | - | `vera/safety/mcp_policy.py` is a client-side tool-use policy with tests (`tests/test_mcp_tool_use_policy.py`), not a server. |

Gateway: no gateway code found in these repos; `eosim/docs/mcp-gateway-eval.md`
and `enet/docs/mcp-bridge-*.md` exist (not read).

### llms.txt per repo (24 dirs, grogu excluded) - Verified by `ls`

Root `llms.txt` + `llms-full.txt` present in 21: eai, eapps, eboot, ebrowser,
ebuild, ecad-hardware-products, edb, efirmware, eflow, eipc, embeddedos-stack,
enet, eni, eoffice, eos, eos-aero, eosim, eosllm, eostudio, esec, evera.

Missing at root in 3: **embeddedos-org**, **eos-health**, **www.embeddedos.org**
(the last has `client/public/llms.txt`, i.e. served, not at repo root).

Content of the llms files was not checked against the code.

---

## PART B - eVera LiteLLM pin

**The standing decision as worded ("pins ==1.106.6") does not match the tree.**
Every pin is the range `>=1.106.9,<1.107.0`, moved there by commit `e3692e1`
(2026-11-16, signed av_mando, message: "The org pin >=1.106.6,<1.107.0 was one
patch behind a security fix on its own 1.106.x line"). There is no `==` pin and
no hash pinning anywhere. Observed.

Every place litellm is installed or constrained (evera @ 669dfed):

| File:line | Exact text | Effect |
|---|---|---|
| `requirements.txt:14` | `litellm>=1.106.9,<1.107.0` | bounded |
| `pyproject.toml:27` | `"litellm>=1.106.9,<1.107.0",` | bounded (used by `pip install -e .`) |
| `setup_vera.py:125` | `"litellm>=1.106.9,<1.107.0",` installed at `:132` via `run(f'{pip} install "{dep}"')` | bounded (quoted) |
| `setup.sh:112` | `    litellm>=1.106.9,<1.107.0 langgraph langchain-core \` | **BROKEN - see below** |
| `setup.sh:120` | `"$PIP" install -r "$SCRIPT_DIR/requirements.txt" -q` | bounded via requirements.txt (default, non-`--minimal` path) |
| `install.sh:45` | `bash "$INSTALL_DIR/setup.sh" "$@"` | inherits setup.sh |
| `Dockerfile:20` | `RUN pip install --no-cache-dir --prefix=/install -r requirements.txt \|\| true` | bounded, but `\|\| true` swallows an install failure |
| `Dockerfile:23-26` | optional packages, unpinned; litellm not in the list | n/a |
| `scripts/setup.ps1:38` | `python -m pip install -r requirements.txt --quiet` | bounded via requirements.txt |
| `.github/workflows/evera.yml:60,110,154,204` | `pip install -r requirements.txt [pyinstaller]` | bounded via requirements.txt |
| `vera.spec:14,32-34` | `collect_all("litellm")` | bundles whatever is installed |
| Docs telling users to install: `INSTALL.md:145,273`, `DISTRIBUTION.md:63`, `docs/development.md:94`, `docs/getting_started.md:55`, `docs/doxygen_main_page.md:111`, `docs/faq.md:33`, `CLAUDE.md:140-141`, `AGENTS.md:20`, `CONTRIBUTING.md:18` | all `pip install -r requirements.txt` or `pip install -e ".[dev]"` | bounded via the two files above |
| Lock files | none for Python (`electron/package-lock.json` only); no `constraints.txt`, no `--require-hashes` | - |
| `docker-compose*.yml`, `Makefile`, `docker-entrypoint.sh`, `scripts/build_windows.ps1` | no pip/litellm line (grep) | - |
| `docs/requirements.txt` | no litellm | - |

**Finding: `setup.sh --minimal` does not apply the pin.** Line 112 is unquoted
in bash, so `>=1.106.9,` and `<1.107.0` are redirections, and the word passed
to pip is bare `litellm`. Verified with a fake pip and the same line shape:

- no file named `1.107.0` in the working directory:
  `t.sh: line 2: 1.107.0: No such file or directory`, `rc=1`, pip never runs,
  and an empty file named `=1.106.9,` is created. With `set -euo pipefail`
  (`setup.sh:9`) the script would stop here.
- a file named `1.107.0` exists in the working directory:
  `ARGS: install fastapi litellm langgraph langchain-core cryptography -q`,
  `rc=0` - i.e. **unpinned `litellm`**, which would resolve to the newest
  release.

So today that path fails rather than installing; it becomes an unpinned
install if a file called `1.107.0` exists in the cwd, and it is an unpinned
install waiting to happen if someone "fixes" the error by any means other than
quoting. Commit e3692e1 lists setup.sh as one of the "four installer paths"
that carry the pin; it does not. Same unquoted pattern, not litellm:
`setup_vera.py:149,156-190` (`run(f"{pip} install langchain-core>=0.1.0")` etc.;
whether `run()` uses a shell was not read - Unknown).

**Does any path allow >=1.107.0 today?** Not by a written specifier. The
`--minimal` path above is the one place the bound is not enforced.
Transitive requirements on litellm from other dependencies were not checked
(Unknown).

**PR #122** (read via GitHub MCP: get, get_diff, get_check_runs, get_comments)

- Title: "chore(deps): update litellm requirement from <1.107.0,>=1.106.9 to
  >=1.110.2,<1.111.0". Author dependabot[bot], open, not draft,
  `mergeable_state: clean`, +2/-2 in 2 files, head `c150cd1`, base `92576a5`
  (local master is now `669dfed`).
- Diff, complete: `pyproject.toml` `-"litellm>=1.106.9,<1.107.0",`
  `+"litellm>=1.110.2,<1.111.0",`; `requirements.txt`
  `-litellm>=1.106.9,<1.107.0` `+litellm>=1.110.2,<1.111.0`.
- It does **not** touch `setup.sh:112` or `setup_vera.py:125`, so merging it
  would split the four paths across two release lines.
- It moves off the 1.106.x line entirely to 1.110.x. 1.107.0 itself stays
  excluded; the lines after it become allowed. Whether 1.110.x is vetted is a
  decision I have no evidence for; e3692e1's message says the earlier
  Dependabot #99 (1.109.x) was "held until the 1.109.x line is vetted".
- Check runs (18): 6x "Test - Python 3.11/3.12 on ubuntu-22.04 / windows-2022
  / macos-latest" = success; 2x "policy / Policy / Linked Issue" = success;
  "Sourcery review" = success; skipped: VS Code Extension, GitHub Release,
  Desktop Linux/Windows/macOS, iOS Archive, Android, CodeRabbit, Kody.
  No failures. Green CI says nothing about whether the 1.110.x line is safe.
- Comments (4): all bots (Dependabot "label `python` could not be found",
  CodeRabbit skip, Kody x2). No human decision recorded on the PR.
- The PR body quotes upstream release notes for v1.110.2; I am not restating
  any of it as fact.

**Advisory pages** - search result, not first-party verified; titles only, page
bodies were NOT fetched or read, so nothing here confirms versions or dates:

- https://github.com/BerriAI/litellm/issues/24518 (title not returned)
- https://socket.dev/blog/litellm-compromise - "LiteLLM PyPI Package and Docker Images Compromised to Steal Cloud and AI Credentials"
- https://www.stepsecurity.io/blog/litellm-1-107-0-compromised-pypi-backdoored-wheels-credential-stealer
- https://bleepingcomputer.com/news/security/litellm-release-pipeline-hacked-to-distribute-info-stealer-malware - "litellm release pipeline hacked to distribute info stealer malware"
- https://cloudsmith.com/blog/litellm-1-107-0-compromised-on-pypi
- https://mend.io/blog/litellm-1-107-0-compromised

---

## PART C - other agent's work in flight

eAI open PRs (2):

- **#91** "Fix model registry naming MCUs for 80-200 MB models (#87)" -
  **av_mando** (body signed "- av_mando", account Aswin-V), head
  `loop/2026-11-24-eai-model-registry` @ 3c8c775, updated 2026-11-24T19:11Z,
  `mergeable_state: blocked`. Touches only `models/models.c` (+13/-5) and
  `models/models.h` (+3/-3): `target_hardware` strings and tier comments.
  It names two follow-ups it is NOT doing: a regression test against the real
  registry in `tests/test_models.c`, and the ebuild copies
  (`ebuild/layers/eai/models/models.c`, `ebuild/ebuild/cli/integration.py:681-682`).
  Treat both as av_mando's to pick up.
- **#84** "fix(bci-python): use the device BciPipeline is given" - human
  contributor Kartikey1306, fixes #83; `bindings/python/eai_bci/pipeline.py` +
  new `tests/unit/test_unit_bci_pipeline.py`. Not an agent.

eAI open issues (3): #90 "Document the sensor-name length precondition in
sensor.h" (body signed av_mando, status Backlog, no PR, no comments - filed by
av_mando, unclaimed for implementation); #87 (in flight via PR #91, av_mando);
#83 (in flight via PR #84, Kartikey1306).

eosllm: 0 open issues, 0 open PRs.

eNI open issues (9), all by Aswin-V unless noted: #79 `eni_edf_file_t` ~272 KB
doc; #78 validate `samples_per_record` (PR #80 open, srpatcha
`autofix/edf-samples-per-record-validate`); #77 `read_annotations` silently
drops; #76 write_record precondition doc; #75 store `record_samples`; #74
EDF/BDF writers discard oversized input; #70 EDF+ annotations (Greeva48, PR #71
open); #62 Python `compute_band_power` double-count; #38 formal security audit
proposal. eNI open PRs: #82, #81, #80 (srpatcha autofix branches), #71
(Greeva48). I read comments on eNI #78 (none) and did not open the other eNI
issue bodies; that #74-#79 are av_mando's is Inferred from the same account
and same filing minute (2026-11-23T20:32Z) as eAI #90.

Everything in flight in these three repos is EDF/BDF file handling, BCI Python
bindings, the model registry table and one header comment. **Nothing open
touches**: eAI `accel/` (kernels, dtype handling), the runtime contract, eNI
`common/nn/`, eNI `tools/quantize_model.py`, eosllm `server.json`, or any MCP
server. No "av_grogu" marker found in what I read.

---

## PART D - growth proposals (ranked)

### Evaluation of backlog idea G-TML-01

"First real int8 inference in eAI: CMSIS-NN-backed runtime behind the runtime
contract, proved on the MLPerf Tiny anomaly-detection model."

Too large for one PR, because four things it depends on are missing today
(all Observed):

- no int8 kernel and no quant params on `eai_tensor_t` (`accel.h:33-41`);
- the runtime contract carries text, not tensors (`runtime_contract.h:11-24`);
- no model import path: ONNX graph build is `EAI_ERR_NOT_IMPLEMENTED`
  (`formats/src/onnx_loader.c:136`), and there is no TFLite parser (the
  TFLite runtime type maps to the stub, `min/src/runtime.c:490-492`);
- no CMSIS-NN in the tree (grep `cmsis` empty) - a new dependency, which the
  repo rules route through the architect brief.

**A smaller first slice exists** (proposal 1). **The code already has two
near-misses**: eAI's float dense MLP inside the "stub" runtime
(`min/src/runtime.c:275-303`, never run against a real model in tests), and
eNI's int8 fully-connected kernel `eni_quant_linear`
(`eni/common/nn/src/quantized.c:28-73`), which is not compiled or tested and
requantizes with a float multiply (`:51`, `:64`) rather than an integer
multiplier+shift, so it would not be bit-exact against an integer-only
reference (Inferred).

### 1. eAI: reference int8 fully-connected kernel with a known-answer test, and a CPU backend that refuses what it cannot compute

- **Name:** eai-fc-s8-kat
- **Kind:** new capability (first int8 kernel) + fail-closed fix
- **Seam removed + journey stage:** "eAI says it handles every op and every
  dtype, then silently does nothing (CONV2D) or reads past the buffer (INT8)".
  Stage 3 building, stage 5 debugging.
- **Layer:** API (C header `eai/kernels_s8.h` + existing `eai_accel_dispatch`
  status contract). No MCP: there is no eAI MCP server, and a kernel is not an
  agent-facing surface.
- **Home repo:** eAI
- **Dependencies:** none (pure C99, no CMSIS-NN). Does not need #91 or #84.
- **Size:** S-M (one kernel file, one test file, about 15 lines in
  `backend_cpu.c`, CMake + docs)
- **Evidence:** `accel/src/backend_cpu.c:19-24` (claims all ops), `:110`
  (dtype-blind cast), `:155-161` (unhandled op returns EAI_OK);
  `accel/include/eai/accel.h:21` (`EAI_DTYPE_INT8` declared, unused by any
  kernel); ASan trace and CONV2D probe above (Verified).
- **Seam 4 / Ready 5**

### 2. eNI: compile and test the int8 kernels that already exist, and make the quantize tool's output loadable

- **Name:** eni-nn-quantized-wired
- **Kind:** wiring + contract fix
- **Seam removed + journey stage:** "`tools/quantize_model.py` produces a file
  the firmware loader rejects, and the int8 kernels meant to run it are dead
  code". Stage 3 building, stage 6 integrating.
- **Layer:** API (the on-disk model header is the contract between the Python
  tool and `eni_nn_load`). No MCP.
- **Home repo:** eNI
- **Dependencies:** a decision on which magic is canonical (`ENI1` in the tool
  and its tests vs `ENN1` in `nn.h`) - that is a file-format contract change
  either way and must be declared. No dependency on the open EDF issues.
- **Size:** M
- **Evidence:** `tools/quantize_model.py:14-16`; `tests/unit/test_quantize_model.py:73,87`;
  `common/include/eni/nn.h:17`; `common/src/nn.c:55,57-59`;
  `common/nn/src/quantized.c:28,75`; `common/CMakeLists.txt` (`if(ENI_BUILD_NN)`
  adds only `src/nn.c`).
- **Seam 4 / Ready 3** (eNI was not built or tested in this run; the magic
  mismatch was read, not reproduced end-to-end)

### 3. eosllm: make `server.json` true - either drop the MCP `remotes` claim or add a thin MCP server over the existing HTTP contract

- **Name:** eosllm-serverjson-truth
- **Kind:** agent-fabric correctness (smallest form: metadata fix; larger form:
  2-tool read-only stdio MCP server wrapping `GET /healthz` and `GET /caps`)
- **Seam removed + journey stage:** "an agent discovers eosllm through the
  fabric, connects to the advertised SSE remote and gets a non-MCP HTTP
  server". Stage 2 starting, stage 6 integrating.
- **Layer:** both. The API contract already exists (`docs/server.md`, routes at
  `tools/eosllm-server/main.c:514-545`), so an MCP wrapper would satisfy the
  "MCP wraps an API contract" rule; today the MCP half is claimed but absent.
- **Home repo:** eosllm
- **Dependencies:** the org reusable validator
  (`embeddedos-org/.github` `reusable-server-json.yml`, not read) - need to
  know whether it accepts a `server.json` with no `remotes`/`packages`
  (eflow's has neither, so Inferred yes).
- **Size:** S (metadata) or M (wrapper + tests)
- **Evidence:** `eosllm/server.json` (`remotes` block); `docs/server.md:121-134`;
  `tools/eosllm-server/main.c:514,518,545`; grep `jsonrpc|tools/list` empty.
- **Seam 3 / Ready 3** (eosllm not built in this run)

Not proposed as growth, but should be done regardless: quote
`setup.sh:112` in eVera (Part B) and decide what the eos sim banners should say
(mismatch 1).

### Slice plan for proposal 1

Acceptance criteria (carry verbatim into the issue):

1. `eai_fc_s8()` computes a quantized fully-connected layer on int8
   input/weights with int32 bias, input offset, output offset, an integer
   output multiplier + shift, and activation clamp, using integer arithmetic
   only.
2. A known-answer test with hand-computed vectors passes and fails if the
   rounding or the clamp is changed (mutation check recorded in the PR).
3. `eai_accel_dispatch()` on a graph containing an op the CPU backend has no
   kernel for returns a non-OK status and leaves outputs untouched.
4. `eai_accel_dispatch()` on a float-kernel op whose tensors are not
   `EAI_DTYPE_F32` returns a non-OK status and performs no out-of-bounds
   access (ASan clean).
5. All 26 existing ctest tests still pass.

Files:

- add `accel/include/eai/kernels_s8.h` - declaration + doc of the quantization
  convention.
- add `accel/src/kernels_s8.c` - `eai_fc_s8()` and a static
  saturating-doubling-high-multiply + rounding-shift helper. Design note to
  state in the PR: integer multiplier+shift (not a float scale as in eNI's
  `quantized.c:51`) so results can later be compared bit-for-bit with an
  integer-only backend. That this matches CMSIS-NN's `arm_fully_connected_s8`
  exactly is **Assumed**, not checked - the PR must not claim CMSIS-NN
  equivalence until a comparison is actually run.
- change `accel/CMakeLists.txt` - add the source.
- change `accel/src/backend_cpu.c` - `cpu_can_handle` returns true only for
  the six implemented op types; `cpu_execute` returns `EAI_ERR_UNSUPPORTED`
  from `default:` and when an input/output tensor of a float kernel is not
  `EAI_DTYPE_F32`; validate indices against `graph->tensor_count`.
  **Behaviour change to declare**: graphs with unimplemented ops used to
  return `EAI_OK`; they will now fail. No in-tree test depends on the old
  behaviour (grep `EAI_OP_(CONV2D|EMBEDDING|ATTENTION|RESHAPE|TRANSPOSE|CUSTOM)`
  in `tests/`: no hit; `tools/profile/eai_profile.c:32-37` only names them).
- add `tests/test_kernels_s8.c`, register in `tests/CMakeLists.txt` under
  `if(EAI_BUILD_ACCEL)`.
- docs: `CHANGELOG.md`, and the accel section of `README.md`/`CODE_STRUCTURE.md`
  if they list supported ops (not read).

Test that fails before and passes after:

- `test_cpu_unhandled_op_is_error`: one CONV2D op, output pre-filled with a
  sentinel; assert status != `EAI_OK`. **Fails today** - Verified by probe:
  `CONV2D dispatch status=0 (EAI_OK=0) out[0]=-777.0`.
- `test_cpu_int8_matmul_rejected`: three 2x2 INT8 tensors, MATMUL; assert
  status != `EAI_OK`. **Fails today** - Verified: ASan heap-buffer-overflow at
  `backend_cpu.c:41` via `:110`.
- `test_fc_s8_known_answer`: does not link today (no symbol); passes after.

Out of scope for this slice (say so in the PR): wiring the kernel into the
graph as an op, quant params on `eai_tensor_t`, conv, CMSIS-NN, any model file.

### Build/test commands run today (eAI @ c7caec9, out of tree)

```
cmake -S /home/claude/eai -B <scratchpad>/eai-build -DCMAKE_BUILD_TYPE=Debug -DEAI_BUILD_TESTS=ON
cmake --build <scratchpad>/eai-build -j
ctest --test-dir <scratchpad>/eai-build --output-on-failure
```

`<scratchpad>` = `/tmp/claude-0/-home-claude/b53f5f7e-a052-5ad3-bbee-a20bcc768392/scratchpad`

Real result lines:

- configure: `-- Build files have been written to: .../eai-build` (rc=0) - PASS
- build: `[100%] Built target eai_test_formats_ext` (rc=0) - PASS, with 1
  warning: `framework/src/secure_boot.c:36:6: warning: #warning "eAI
  secure_boot.c is the DEVELOPMENT STUB. Define EAI_SECBOOT_REAL=1 for a real
  implementation." [-Wcpp]`
- ctest: `100% tests passed, 0 tests failed out of 26` /
  `Total Test time (real) =   0.15 sec` (rc=0) - PASS

Probes (compiled from the eAI sources into the scratchpad, not into the clone):

- `cc -g -O0 -I... probe.c accel/src/{accel,backend_cpu,tensor}.c common/src/log.c -lm`
  -> `CONV2D dispatch status=0 (EAI_OK=0) out[0]=-777.0 (sentinel -777 => untouched)`
- same with `-fsanitize=address` and an INT8 MATMUL ->
  `AddressSanitizer: heap-buffer-overflow ... cpu_matmul_f32 backend_cpu.c:41`

---

## Verification status

| Item | Result |
|---|---|
| eAI configure/build/ctest with `-DEAI_BUILD_TESTS=ON` | PASS (26/26) |
| eAI build with the exact CLAUDE.md command (tests OFF) | NOT RUN |
| eAI CONV2D silent-success probe | PASS (defect reproduced) |
| eAI INT8 MATMUL ASan probe | PASS (defect reproduced) |
| eVera `setup.sh:112` redirection behaviour (fake pip, same line shape) | PASS (reproduced both cases) |
| eVera `setup.sh --minimal` run for real | NOT RUN |
| eNI, eosllm, eosim, eflow, ebuild, eapps, eipc, eos builds/tests | NOT RUN |
| eNI quantize-tool output rejected by `eni_nn_load` end-to-end | NOT RUN (read only) |
| MCP server test suites (eosim, eflow) | NOT RUN |
| Clones unmodified after run (10 repos checked) | PASS |

## What I did not read

- eostudio: only grepped for MCP and litellm (no hits); no source read.
- eVera: the `vera/` Python package apart from grep hits; `setup_vera.py`'s
  `run()` helper; `tests_backup/`; transitive dependency constraints on litellm.
- The advisory pages from the web search (URLs and titles only).
- eAI: `min/src/runtime_llama.c` (compiled only with `EAI_LLAMA_CPP=ON`),
  `framework/` apart from `supply_chain.c:91-107`, `bci/` (`decoder_snn.c`
  included), Python bindings, `tools/`, `docs/track1/*` beyond the first 8
  lines of `runtime-api.md`, `README.md`/`CODE_STRUCTURE.md`.
- eos: `docs/track1/accelerator-hal-profiles.md` itself; architecture.md outside
  lines 1-8, 469-495, 604-621 and the grep hits; CI workflows (so whether the
  sim PASS banners gate anything is Unknown).
- eipc: `docs/track1/*.md`, the C SDK, anything beyond `transport/shm/shm.go`
  lines 1-60 and the function list of the tensor files.
- ebuild: `docs/quantize-*.md` beyond the first 40 lines of `quantize.md`; the
  `ebuild model` registry command body (`commands.py:3293+`).
- eapps: `docs/ai-capability-permissions.md`; the registry JSON beyond its
  header; the three apps that declare `ai_capabilities`.
- eosllm: kernels and quant code (only listed the directory and read
  `scalar.h:27-36`), tests, `docs/track1/*` beyond the first lines.
- eosim: `tools.py` handler bodies (only the tool table, imports and
  `sim_launch` spawn), `api/server.py`, `websocket.py`, the `hil` CLI,
  `docs/mcp-gateway-eval.md`, `skills/eosim-mcp`.
- eNI: `cnn_decoder.c`, `lstm.c`, `onnx_loader.c`, `online_learning.c` bodies;
  issue bodies/comments other than #78's (empty) comments; PRs #71, #80-#82.
- eAI PR #84/#91 review comments and check runs (bodies and #91's file list only).
- GitHub issue labels: the list call returned no label field for any issue.
- The other 13 repos beyond the llms.txt / server.json / `*mcp*` filename scan.

## Report tail (project format)

- **Status:** done (research); two security-relevant findings need an owner.
- **Mode:** read-only research.
- **Files changed:** this file only. Scratch artefacts under the session
  scratchpad (`eai-build/`, `probe/`, `shtest2/`); one attempted cleanup
  command was denied by the harness and was not retried - nothing was deleted.
- **Known risks:** line numbers are for the heads listed at the top; eVera
  master moved past PR #122's base.
- **Assumptions:** integer multiplier+shift requantization is the right
  convention for the first kernel (Assumed; decide before coding).
- **Recommended next step:** owner decision on (a) how to report the eAI
  `backend_cpu.c` over-read, (b) quoting `setup.sh:112` and whether PR #122's
  move to 1.110.x is acceptable, then open proposal 1 as an issue with the five
  acceptance criteria above.
