# Channels

A channel groups packages of shared interest.
A package can appear in several channels. For example, both [AI](ai.toml) and
[Storage & Networking](storage-net.toml) list `openmpi`.

Each channel is defined in a TOML file. `specs` lists the packages of interest
and `tracked-by` identifies who follows them.

## Current channels

### @openRuyi-Project/channel-base: Base

Core system software, language runtimes, build tools and installation.

### @openRuyi-Project/channel-kernel: Kernel

Linux kernel, RISC-V hardware enablement, kernel interfaces, tracing and testing.

### @openRuyi-Project/channel-ai: AI & Accelerated Computing

AI frameworks, CPU and accelerator backends, training and inference on RISC-V.

### @openRuyi-Project/channel-storage-net: Storage & Networking

Distributed storage, high-performance I/O and networking on RISC-V, including Ceph, SPDK, DPDK and RDMA.

### @openRuyi-Project/channel-cloud: Cloud Computing

Virtualization, containers, Kubernetes and cloud infrastructure on RISC-V.

### @openRuyi-Project/channel-graphics: Graphics

GPU drivers, hardware acceleration and display support for Linux desktops on RISC-V.

## Package importance

Package importance is measured relative to the interests declared in each channel.

Scores range from 0 to 100. They account for both the dependencies a package
needs and the packages that rely on it. Build and runtime dependencies both
count, with shorter paths carrying more weight.

A package can rank highly through its importance to a single channel or
through its relevance to several.
