# Copyright © 2026 Shailesh Arora. All rights reserved.
Name:           helix-reliability
Version:        1.0.0
Release:        1%{?dist}
Summary:        HELIX — Enterprise Reliability Intelligence & Control Plane
License:        LicenseRef-Proprietary
BuildArch:      noarch
Requires:       python3 >= 3.11
Source0:        helix.pyz
Source1:        helix
Source2:        NOTICE.md
Source3:        THIRD_PARTY.md

%description
Local reliability analysis and reservation laboratory.

%prep
%setup -q -c -T
cp %{SOURCE2} NOTICE.md
cp %{SOURCE3} THIRD_PARTY.md

%build

%install
install -Dm0644 %{SOURCE0} %{buildroot}%{_prefix}/lib/helix/helix.pyz
install -Dm0755 %{SOURCE1} %{buildroot}%{_bindir}/helix-reliability

%files
%license NOTICE.md THIRD_PARTY.md
%{_bindir}/helix-reliability
%{_prefix}/lib/helix/
