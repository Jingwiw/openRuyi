# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname cerberus

Name:           python-%{srcname}
Version:        1.3.8
Release:        %autorelease
Summary:        Schema and data validation for Python dictionaries
License:        ISC
URL:            https://github.com/pyeve/cerberus
VCS:            git:https://github.com/pyeve/cerberus.git
# The PyPI source distribution omits the test suite.
#!RemoteAsset:  sha256:3eb480747f6b6dc6e3e6854f8388d03a2269a8fa18429b3e4a01aee01706fb03
Source0:        https://github.com/pyeve/cerberus/archive/refs/tags/%{version}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Cerberus validates and normalizes Python dictionaries against schemas.
It supports extending the available validation rules and data types.

%generate_buildrequires
%pyproject_buildrequires

%check -a
%pytest cerberus/tests

%files -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
