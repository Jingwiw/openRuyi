# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name system-deps
%global full_version 9.0.1
%global pkgname system-deps-9

Name:           rust-system-deps-9
Version:        9.0.1
Release:        %autorelease
Summary:        System dependency discovery for Cargo builds
License:        MIT OR Apache-2.0
URL:            https://github.com/gdesmott/system-deps
#!RemoteAsset:  sha256:db551ad38aac61d5e0343e0eeeb0163be3115c4e23b6a025959570ee0c03c67d
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# Select the cfg-expr series used by librsvg; https://gitlab.gnome.org/GNOME/librsvg/-/blob/2.63.4/Cargo.lock
Patch2000:      2000-select-cfg-expr-series.patch

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

Requires:       crate(cfg-expr-0.20/default) >= 0.20.8
Requires:       crate(cfg-expr-0.20/targets) >= 0.20.8
Requires:       crate(heck-0.5/default) >= 0.5.0
Requires:       crate(pkg-config-0.3/default) >= 0.3.34
Requires:       crate(toml-1/parse) >= 1.0.0
Requires:       crate(toml-1/std) >= 1.0.0
Requires:       crate(version-compare-0.2/default) >= 0.2.0

%description
system-deps reads system library requirements from Cargo.toml and uses pkg-
config to locate the libraries for a build script.

%package     -n %{name}+binary
Summary:        Rust system-deps feature "binary"
Provides:       crate(%{pkgname}/binary) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/binary) >= 9.0.1
Requires:       crate(toml-1/parse) >= 1.0.0
Requires:       crate(toml-1/serde) >= 1.0.0
Requires:       crate(toml-1/std) >= 1.0.0
Requires:       crate(which-8/default) >= 8.0.0

%description -n %{name}+binary
This package pulls in the dependencies for the "binary" feature of the
system-deps crate.

%package     -n %{name}+gz
Summary:        Rust system-deps feature "gz"
Provides:       crate(%{pkgname}/gz) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/gz) >= 9.0.1

%description -n %{name}+gz
This package pulls in the dependencies for the "gz" feature of the system-
deps crate.

%package     -n %{name}+inno
Summary:        Rust system-deps feature "inno"
Provides:       crate(%{pkgname}/inno) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/inno) >= 9.0.1

%description -n %{name}+inno
This package pulls in the dependencies for the "inno" feature of the
system-deps crate.

%package     -n %{name}+pkg
Summary:        Rust system-deps feature "pkg"
Provides:       crate(%{pkgname}/pkg) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/pkg) >= 9.0.1

%description -n %{name}+pkg
This package pulls in the dependencies for the "pkg" feature of the system-
deps crate.

%package     -n %{name}+system-deps-meta
Summary:        Rust system-deps feature "system-deps-meta"
Provides:       crate(%{pkgname}/system-deps-meta) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/default) >= 9.0.1

%description -n %{name}+system-deps-meta
This package pulls in the dependencies for the "system-deps-meta" feature
of the system-deps crate.

%package     -n %{name}+xz
Summary:        Rust system-deps feature "xz"
Provides:       crate(%{pkgname}/xz) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/xz) >= 9.0.1

%description -n %{name}+xz
This package pulls in the dependencies for the "xz" feature of the system-
deps crate.

%package     -n %{name}+zip
Summary:        Rust system-deps feature "zip"
Provides:       crate(%{pkgname}/zip) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(system-deps-meta-9/zip) >= 9.0.1

%description -n %{name}+zip
This package pulls in the dependencies for the "zip" feature of the system-
deps crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
