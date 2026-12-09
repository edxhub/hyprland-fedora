Name:           hyprshutdown
Version:        0.1.2
Release:        %(echo $(( $(git rev-list --count $(git log -n 1 -S "Version:" --pretty=format:%H -- *.spec 2>/dev/null)..HEAD -- . 2>/dev/null || echo 0) + 1 )))%{?dist}
Summary:        A graceful shutdown utility for Hyprland
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/%{name}
Source:         %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# https://fedoraproject.org/wiki/Changes/EncourageI686LeafRemoval
ExcludeArch:    %{ix86}

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  glaze-devel

BuildRequires: 	pkgconfig(hyprlang)
BuildRequires: 	pkgconfig(hyprutils)
BuildRequires: 	pkgconfig(hyprtoolkit)
BuildRequires: 	pkgconfig(libdrm)
BuildRequires: 	pkgconfig(pixman-1)
BuildRequires: 	pkgconfig(wayland-client)
BuildRequires: 	systemd-devel

Requires:	(hyprland or hyprland-git)
Requires:	systemd

%description
hyprshutdown is a graceful shutdown/logout utility for Hyprland, which prevents apps from crashing / dying unexpectedly.

%prep
%autosetup

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/hyprshutdown

%changelog
%autochangelog
