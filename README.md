# llama.cpp

![llama.cpp](https://raw.githubusercontent.com/ggml-org/llama-brand/refs/heads/master/logo/svg/cover/llama-cpp/cover-llama-cpp-dark.svg)

<div align="center">

<b>LLM inference in C/C++</b>

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Release](https://img.shields.io/github/v/release/ggml-org/llama.cpp?color=brightgreen)](https://github.com/ggml-org/llama.cpp/releases?q=tag:v1)
[![Nightly](https://img.shields.io/github/v/release/ggml-org/llama.cpp?label=nightly&filter=b*&color=orange)](https://github.com/ggml-org/llama.cpp/releases?q=b)
[![Server](https://img.shields.io/github/actions/workflow/status/ggml-org/llama.cpp/server.yml?label=Server)](https://github.com/ggml-org/llama.cpp/actions/workflows/server.yml)
[![Docker](https://img.shields.io/github/actions/workflow/status/ggml-org/llama.cpp/docker.yml?label=Docker)](https://github.com/ggml-org/llama.cpp/actions/workflows/docker.yml)
[![Winget](https://img.shields.io/github/actions/workflow/status/ggml-org/llama.cpp/winget.yml?label=Winget)](https://github.com/ggml-org/llama.cpp/actions/workflows/winget.yml)

[v1.0.0](https://huggingface.co/blog/ggml-org/llama-cpp-v1) / [ggml](https://github.com/ggml-org/ggml) / [ops](https://github.com/ggml-org/llama.cpp/blob/master/docs/ops.md) / [maintainer PRs](https://github.com/ggml-org/llama.cpp/pulls?q=is%3Apr%20is%3Aopen%20draft%3AFalse%20(author%3Asanmai%20OR%20author%3Argerganov%20OR%20author%3AKitaitiMakoto%20OR%20author%3Adanbev%20OR%20author%3Aaldehir%20OR%20author%3Amax-krasnyansky%20OR%20author%3ACISC%20OR%20author%3Aggerganov%20OR%20author%3Aam17an%20OR%20author%3Ajhen0409%20OR%20author%3Abartowski1182%20OR%20author%3Anikwen%20OR%20author%3Ahipudding%20OR%20author%3Aravi9%20OR%20author%3AServeurpersoCom%20OR%20author%3Athelittlefireman%20OR%20author%3Apwilkin%20OR%20author%3Areeselevine%20OR%20author%3Angxson%20OR%20author%3Ajeffbolznv%20OR%20author%3Amarty1885%20OR%20author%3A0cc4m%20OR%20author%3ATitaniumtown%20OR%20author%3Aangt%20OR%20author%3AIMbackK%20OR%20author%3Aarthw%20OR%20author%3AJohannesGaessler%20OR%20author%3AORippler%20OR%20author%3Aruixiang63%20OR%20author%3Axctan%20OR%20author%3AmasterFoad%20OR%20author%3Aallozaur%20OR%20author%3AAndreas-Krebbel%20OR%20author%3Ayomaytk%20OR%20author%3Aaendk%20OR%20author%3Awine99%20OR%20author%3Agaugarg-nv%20OR%20author%3Ataronaeo%20OR%20author%3Aforforever73%20OR%20author%3Achaxu01%20OR%20author%3Alhez%20OR%20author%3AAlekseiNikiforovIBM%20OR%20author%3Anetrunnereve%20OR%20author%3Afairydreaming%20OR%20author%3Aynankani%20OR%20author%3Aanujj%20OR%20author%3AAaronStGeorge%20OR%20author%3Aanavp-nvidia%20OR%20author%3AGeramy%20OR%20author%3Atboinovski1%20OR%20author%3Awanghqc)%20sort%3Aupdated-desc) / [dev stats](https://github.com/ggml-org/llama.cpp-dev) / [lib llama API](https://github.com/ggml-org/llama.cpp/issues/9289) / [llama-server REST API](https://github.com/ggml-org/llama.cpp/issues/9291)

</div>

## Description

The main goal of `llama.cpp` is to enable LLM (and MLLM) inference with minimal setup and state-of-the-art performance on a wide range of hardware - locally and in the cloud.

The `llama.cpp` project is built on top of the [ggml](https://github.com/ggml-org/ggml) library.

## Quick start

A few options to get `llama.cpp` installed on your machine:

```bash
# curl
curl -LsSf https://llama.app/install.sh | sh

# powershell
irm https://llama.app/install.ps1 | iex
```

- Visit https://llama.app and follow the instructions
- Run with Docker - see our [Docker documentation](docs/docker.md)
- Download pre-built binaries from the [releases page](https://github.com/ggml-org/llama.cpp/releases)
- Build from source by cloning this repository - check out [our build guide](docs/build.md)

Once installed:

```sh
# Download and run a model directly from Hugging Face
llama cli -hf ggml-org/Qwen3.5-0.8B-GGUF

# Launch OpenAI-compatible API server
llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF
```

<table align="center">
    <tr>
        <td align="center" width=50%>
            <img width="1310" height="888" alt="VLM session with `llama cli`" src="https://github.com/user-attachments/assets/88726b48-1713-48aa-a525-95a02e78afc4" />
            <i>VLM session with <b>llama cli</b></i>
        </td>
        <td align="center">
            <img width="1392" height="958" alt="Llama Chat, the built-in chat app, against `llama serve` running Qwen 3.6" src="https://github.com/user-attachments/assets/b402f972-2e32-4def-8771-8d849f08cf2e" />
            <i>Llama Chat, the built-in chat app, against <b>llama serve</b></i>
        </td>
    </tr>
<table>

## Documentation

#### Tools

- [cli](tools/cli/README.md)
- [completion](tools/completion/README.md)
- [server](tools/server/README.md)
- [Text-to-speech (TTS) models](docs/multimodal/tts.md)
- [GBNF grammars](grammars/README.md)

#### Development

- [How to build](docs/build.md)
- [Running on Docker](docs/docker.md)
- [Build on Android](docs/android.md)
- [Multi-GPU usage](docs/multi-gpu.md)
- [Performance troubleshooting](docs/development/token_generation_performance_tips.md)
- [GGML tips & tricks](https://github.com/ggml-org/llama.cpp/wiki/GGML-Tips-&-Tricks)
- [XCFramework](docs/xcframework.md)
- [Completions](docs/completions.md)
- [Models](docs/models.md)
- [Release process](docs/release.md)

## Contributing

- Contributors can open PRs
- Collaborators will be invited based on contributions
- Maintainers can push to branches in the `llama.cpp` repo and merge PRs into the `master` branch
- Any help with managing issues, PRs and projects is very appreciated!
- Read the [CONTRIBUTING.md](CONTRIBUTING.md) for more information

## Acknowledgements

- [yhirose/cpp-httplib](https://github.com/yhirose/cpp-httplib) - Single-header HTTP server, used by `llama-server` - MIT license
- [google/wuffs](https://github.com/google/wuffs) - Single-file image format decoder, used by multimodal subsystem - Apache 2.0 or MIT license
- [nlohmann/json](https://github.com/nlohmann/json) - Single-header JSON library, used by various tools/examples - MIT License
- [mackron/miniaudio](https://github.com/mackron/miniaudio) - Single-header audio format decoder, used by multimodal subsystem - Public domain
- [sheredom/subprocess.h](https://github.com/sheredom/subprocess.h) - Single-header process launching solution for C and C++ - Public domain
## 本地 TP2 / Glimmer 生产引擎改动记录（2026-12，wannagoxuf）

> fork 维护者添加。GPU 0/1 生产引擎（Muse-Glimmer-1.5-30B，llama-server @12347）的源码改动都在下列 `tp2-*` 分支，全部基于本仓库 `master`（上游基线）+ 一个本地基线提交 `d8425154`（glimmer-turbo 生产树 2026-12-21 快照）。主线 = **`tp2-m25-merge`**（生产血统，189 提交，与生产二进制构建同源）。

### 主线 `tp2-m25-merge`（生产在用）

TP2 张量并行（Glimmer-30B 双卡 4090）的全部改动，按里程碑：

- **TP2 基座（M2-M3）**：`supports_embd_row` 对齐上游（decode 21→190 tok/s，9 倍）；output.weight MIRRORED 全词表；Q4_U×meta backend 分片修复；NCCL one-shot all-reduce（GGML_CUDA_ALLREDUCE=oneshot）+ 压缩类型参数化；NCCL wire=f32 静默走 BF16 修复。
- **调度（TP2-sched M17-M22）**：冷大独占调度 + KV book-keeping reserve（M17）；idle-slot KV 先存档再驱逐（M18）；预算门只计 admitted 槽（M18 fix）；backfill 出队时 KV 准入门 + 防饿死（M20/M20 fix）；按需 idle-slot KV 保留（M21，GLIMMER_IDLE_KEEP）；投机初始化后预留计算缓冲——**首请求省 3.5s**（M22-prewarm）。
- **no-recompute 等待制（12-24/25 主人令）**：消灭一切全量重算路径——prompt cache restore 失败改为**等待重试**而非照常 launch 全量重算（几百秒级）；restore-evict 逐槽驱逐 + 排队任务 sticky 槽保护；死锁/自愈/日志洪水三处 review 修复。
- **prefill/mask**：B0 并行 per-token attn mask 填充（GLIMMER_MASK_PARALLEL，默认关）；B1 KQ mask 设备端生成（GGML_OP_ATTN_MASK_BUILD，默认关）+ seq_to_stream cells 正确性修复；context checkpoint INFO 日志；HOSTBUF probe（dladdr 归因 pinned 分配）。
- **其它**：多模态前缀复用（GLIMMER_MM_CACHE_REUSE）+ 强制同槽（GLIMMER_SLOT_STICKY）；树模式自动 solo（GLIMMER_TREE_AUTO_SOLO）；归约精度按张量大小分级（GGML_CUDA_AR_F32_MAX_NE）；草稿器零拷贝读 target 特征；oneshot NCCL 粘性错误崩溃修复。

### 工作链分支（主线的前身，留档）

| 分支 | 内容 |
|------|------|
| `tp2` | TP2 张量并行基础（Q/K/V/O+FFN 头切两卡 + all-reduce，1M 上下文） |
| `tp2-sched` | server 调度链（M17-M22 + no-recompute，merge 前形态） |
| `tp2-prefill` | prefill/mask 探针与并行填充 |
| `tp2-restore-fix` | restore-evict 恢复路径修复 + 独立功能测试 |
| `tp2-m25-mask-gpu` | M25 B1 GPU mask 生成（后并入主线） |
| `tp2-draft` / `tp2-host` / `tp2-ar` | 草稿器零拷贝 / NCCL 粘性崩溃修复 / one-shot all-reduce |

### 收益（生产实测）

- **decode 21→190 tok/s**（`supports_embd_row` 对齐，9 倍）；两卡 TP2 上线，**1M 上下文**。
- **首请求省 3.5s**（M22 预热，4916MiB attn 掩码预留图提前分配）。
- **消灭全量重算**：prompt cache restore 失败不再触发几百秒级全量重算，改等待重试（秒级）。
- **批量 decode 8 路并发 82 tok/s**（单卡原型）；Q4_K 原生 GGUF 引擎与 llama.cpp 逐 token 一致。
- NCCL one-shot + 压缩：decode +5% / prefill +19%（M2 实测）。