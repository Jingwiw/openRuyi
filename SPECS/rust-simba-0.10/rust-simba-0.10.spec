# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name simba
%global full_version 0.10.2
%global pkgname simba-0.10

Name:           rust-simba-0.10
Version:        0.10.2
Release:        %autorelease
Summary:        Scalar and SIMD algebra traits
License:        Apache-2.0
URL:            https://github.com/dimforge/simba
#!RemoteAsset:  sha256:f1a7200d82ff1c7b4235efd12f11e2537a402c91cf83a5cb97ce80eef787fde7
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(approx-0.5) >= 0.5.0
Requires:       crate(num-complex-0.4) >= 0.4.0
Requires:       crate(num-traits-0.2) >= 0.2.11

%description
simba provides traits for expressing algebraic operations over scalar
values and SIMD vectors.

%package     -n %{name}+cordic
Summary:        SIMD algebra for Rust - feature "cordic"
Provides:       crate(%{pkgname}/cordic) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(cordic-0.1/default) >= 0.1.0

%description -n %{name}+cordic
This package pulls in the dependencies for the "cordic" feature of the
simba crate.

%package     -n %{name}+decimal
Summary:        SIMD algebra for Rust - feature "decimal"
Provides:       crate(%{pkgname}/decimal) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(decimal-2) >= 2.0.0

%description -n %{name}+decimal
This package pulls in the dependencies for the "decimal" feature of the
simba crate.

%package     -n %{name}+fixed
Summary:        SIMD algebra for Rust - feature "fixed"
Provides:       crate(%{pkgname}/fixed) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(fixed-1/default) >= 1.0.0

%description -n %{name}+fixed
This package pulls in the dependencies for the "fixed" feature of the simba
crate.

%package     -n %{name}+libm
Summary:        SIMD algebra for Rust - feature "libm"
Provides:       crate(%{pkgname}/libm) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(num-traits-0.2/libm) >= 0.2.11

%description -n %{name}+libm
This package pulls in the dependencies for the "libm" feature of the simba
crate.

%package     -n %{name}+libm-force
Summary:        SIMD algebra for Rust - feature "libm_force"
Provides:       crate(%{pkgname}/libm-force) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libm-0.2/default) >= 0.2.15

%description -n %{name}+libm-force
This package pulls in the dependencies for the "libm_force" feature of the
simba crate.

%package     -n %{name}+partial-fixed-point-support
Summary:        SIMD algebra for Rust - feature "partial_fixed_point_support"
Provides:       crate(%{pkgname}/partial-fixed-point-support) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/cordic) = %{version}
Requires:       crate(%{pkgname}/fixed) = %{version}

%description -n %{name}+partial-fixed-point-support
This package pulls in the dependencies for the
"partial_fixed_point_support" feature of the simba crate.

%package     -n %{name}+rand
Summary:        SIMD algebra for Rust - feature "rand"
Provides:       crate(%{pkgname}/rand) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-0.10/default) >= 0.10.0

%description -n %{name}+rand
This package pulls in the dependencies for the "rand" feature of the simba
crate.

%package     -n %{name}+rkyv
Summary:        SIMD algebra for Rust - feature "rkyv" and 1 more
Provides:       crate(%{pkgname}/rkyv) = %{version}
Provides:       crate(%{pkgname}/rkyv-serialize) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rkyv-0.7/default) >= 0.7.0

%description -n %{name}+rkyv
This package pulls in the dependencies for the "rkyv" feature of the simba
crate.

It also provides the "rkyv-serialize" feature.

%package     -n %{name}+serde
Summary:        SIMD algebra for Rust - feature "serde"
Provides:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1) >= 1.0.0

%description -n %{name}+serde
This package pulls in the dependencies for the "serde" feature of the simba
crate.

%package     -n %{name}+serde-serialize
Summary:        SIMD algebra for Rust - feature "serde_serialize"
Provides:       crate(%{pkgname}/serde-serialize) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(fixed-1/serde) >= 1.0.0

%description -n %{name}+serde-serialize
This package pulls in the dependencies for the "serde_serialize" feature of
the simba crate.

%package     -n %{name}+std
Summary:        SIMD algebra for Rust - feature "std" and 2 more
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/portable-simd) = %{version}
Provides:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wide-1/std) >= 1.5.0

%description -n %{name}+std
This package pulls in the dependencies for the "std" feature of the simba
crate.

It also provides the "default" and "portable_simd" features.

%package     -n %{name}+wide
Summary:        SIMD algebra for Rust - feature "wide"
Provides:       crate(%{pkgname}/wide) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wide-1) >= 1.5.0

%description -n %{name}+wide
This package pulls in the dependencies for the "wide" feature of the simba
crate.

%files
%license LICENSE
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
