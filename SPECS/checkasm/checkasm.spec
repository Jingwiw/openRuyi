# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           checkasm
Version:        1.2.0
Release:        %autorelease
Summary:        Test framework for assembly implementations
License:        BSD-2-Clause AND ISC
URL:            https://code.videolan.org/videolan/checkasm
VCS:            git:https://code.videolan.org/videolan/checkasm.git
#!RemoteAsset:  sha256:bfcbcd769cb4c03e196a4802c303acab7cc22010e846821f0385400775cc7616
Source0:        %{url}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildSystem:    meson

BuildOption(prep):  -n %{name}-v%{version}
BuildOption(conf):  -Ddefault_library=static
BuildOption(conf):  -Ddocs=disabled
BuildOption(conf):  -Dtests=enabled

BuildRequires:  meson >= 0.64.0
%ifarch x86_64
BuildRequires:  nasm
%endif

%description
Checkasm compares assembly routines against reference implementations and
checks that they preserve the calling convention.

%files
%doc README.md
%license LICENSE
%{_includedir}/checkasm/
%{_libdir}/libcheckasm.a
%{_libdir}/pkgconfig/checkasm.pc

%changelog
%autochangelog
