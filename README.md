<div align="center">

# jf200s

写系统软件的人 · Windows 底层 · 性能 · 给 AI 编码代理造工具

<br>

![C#](https://img.shields.io/badge/C%23-512BD4?style=flat&logo=csharp&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=flat&logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=flat&logo=rust&logoColor=white)
![PowerShell](https://img.shields.io/badge/PowerShell-5391FE?style=flat&logo=powershell&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)

</div>

<br>

> 用 AI 写代码，但写的是能跑在生产里的东西。

<br>

## 项目

| 项目 | 说明 |
|---|---|
| **[TaskMgrLite](https://github.com/jf200s/TaskMgrLite)**<br><sub>C# · Apache-2.0</sub> | 更快到达的 Windows 任务管理器替代品。不用 WMI 和 PerformanceCounter，直接解析 `NtQuerySystemInformation`，零分配。热启动中位 812 ms，450 进程长跑专用工作集 <69 MB，Gen2 GC 为 0。 |
| **[winbash](https://github.com/jf200s/winbash)**<br><sub>Go · MIT</sub> | 给在 Windows 上干活的 AI 用的常驻 shell。AI 熟悉 bash 但 bash 管不了 Windows，pwsh 管得了却每次冷启 ~480 ms —— winbash 让两者不必二选一。重复调用比冷启 pwsh 快 20.6×。 |
| **[reasonix-workflow-kit](https://github.com/jf200s/reasonix-workflow-kit)**<br><sub>MIT</sub> | 给 AI 代理的可移植工作约定：先调查再改、验证与改动规模匹配、如实报告。1 个 skill + 1 页会话启动参考。 |
| **[reasonix-theme-sepia-plain](https://github.com/jf200s/reasonix-theme-sepia-plain)**<br><sub>CC0-1.0</sub> | 无壁纸的暖灰棕主题。每套 28 个纯声明式 token，运行时零加载。 |

<br>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jf200s/jf200s/main/contributions-dark.svg">
  <img alt="GitHub 贡献图" src="https://raw.githubusercontent.com/jf200s/jf200s/main/contributions.svg">
</picture>

<sub>过去一年的贡献 · 每日自动更新</sub>
</div>
