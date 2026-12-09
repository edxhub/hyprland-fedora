Name:           python-screeninfo
Version:        0.8.1
Release:        %(echo $(( $(git rev-list --count $(git log -n 1 -S "Version:" --pretty=format:%H -- *.spec 2>/dev/null)..HEAD -- . 2>/dev/null || echo 0) + 1 )))%{?dist}
Summary:        Fetch location and size of physical screens

License:        MIT
URL:            https://github.com/rr-/screeninfo
Source:         %{url}/archive/%{version}/screeninfo-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  %{py3_dist pytest}

%global _description %{expand:
Fetch location and size of physical screens.}

%description %_description

%package -n python3-screeninfo
Summary:        %{summary}

%description -n python3-screeninfo %_description

%prep
%autosetup -p1 -n screeninfo-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files screeninfo

%check
%pytest

%files -n python3-screeninfo -f %{pyproject_files}
%doc README.md
%license LICENSE.md

%changelog
%autochangelog
