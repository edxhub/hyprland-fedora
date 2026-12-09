Name:           awww
Version:        0.12.1
Release:        %(echo $(( $(git rev-list --count $(git log -n 1 -S "Version:" --pretty=format:%H -- *.spec 2>/dev/null)..HEAD -- . 2>/dev/null || echo 0) + 1 )))%{?dist}
Summary:        Efficient animated wallpaper daemon for wayland, controlled at runtime
License:        GPL-3.0-only AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND BSD-3-Clause AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR NCSA) AND (CC0-1.0 OR Apache-2.0) AND (MIT OR Apache-2.0 OR Zlib) AND (Unlicense OR MIT) AND Zlib

URL:            https://codeberg.org/LGFae/%{name}
Source0:        %{url}/archive/v%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.zst

BuildRequires:  cargo-rpm-macros >= 24
BuildRequires:  pkgconfig(dav1d)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  scdoc

Obsoletes:      swww <= 0.11.2

%global _description %{expand:
%{summary}.}

%description %{_description}

%prep
%autosetup -p1 -n %{name}
tar -xf %{SOURCE1}
%cargo_prep -v vendor

%build
%cargo_build -f avif
./doc/gen.sh
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies
%{cargo_vendor_manifest}

%install
install -Dpm755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -Dpm755 target/release/%{name}-daemon %{buildroot}%{_bindir}/%{name}-daemon
install -Dpm644 completions/_%{name} %{buildroot}%{zsh_completions_dir}/_%{name}
install -Dpm644 completions/%{name}.bash %{buildroot}%{bash_completions_dir}/%{name}
install -Dpm644 completions/%{name}.fish %{buildroot}%{fish_completions_dir}/%{name}.fish
install -Dpm644 completions/%{name}.elv %{buildroot}%{_datadir}/elvish/lib/completions/%{name}.elv
install -Dpm644 ./doc/generated/*.1 -t %{buildroot}%{_mandir}/man1

%files
%license LICENSE
%license LICENSE.dependencies
%license cargo-vendor.txt
%doc CHANGELOG.md
%doc README.md
%{_bindir}/%{name}
%{_bindir}/%{name}-daemon
%{_mandir}/man1/%{name}*.1.*
%{bash_completions_dir}/%{name}
%{fish_completions_dir}/%{name}.fish
%{zsh_completions_dir}/_%{name}
%{_datadir}/elvish/lib/completions/%{name}.elv

%changelog
%autochangelog
