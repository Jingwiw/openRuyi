# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           dav1d
Version:        1.5.5
Release:        %autorelease
Summary:        A fast and small AV1 decoder
License:        BSD-2-Clause AND ISC
URL:            https://code.videolan.org/videolan/dav1d
#!RemoteAsset:  sha256:ca96b1d0ba3f01f55de7231d775892b64994ba061aaeeaaa4f662a390b3abf9e
Source0:        https://downloads.videolan.org/pub/videolan/%{name}/%{version}/%{name}-%{version}.tar.xz
#!RemoteAsset:  sha256:4c669b60f8f5e4ea4a7808787a1ee3a2de9cc01a6a4c1101d7d2a698a66c06ff
Source1:        https://code.videolan.org/videolan/dav1d-test-data/-/archive/%{version}/dav1d-test-data-%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Dtestdata_tests=true
BuildOption(conf):  -Dxxhash_muxer=enabled

BuildRequires:  meson >= 0.54.0
%ifarch x86_64
BuildRequires:  nasm >= 2.14
%endif
BuildRequires:  pkgconfig(checkasm)
BuildRequires:  pkgconfig(libxxhash)

%description
dav1d is a cross-platform, high-performance AV1 decoder focused on speed
and correctness.

%package        devel
Summary:        Development files for dav1d
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains the header files and libraries needed to develop
applications that use the dav1d AV1 decoder library.

%prep -a
mkdir -p tests/dav1d-test-data
tar -xf %{SOURCE1} --strip-components=1 -C tests/dav1d-test-data

%files
%doc CONTRIBUTING.md doc/PATENTS NEWS README.md THANKS.md
%license COPYING
%{_bindir}/dav1d
%{_libdir}/libdav1d.so.7*

%files devel
%{_includedir}/dav1d
%{_libdir}/libdav1d.so
%{_libdir}/pkgconfig/dav1d.pc

%changelog
%autochangelog
