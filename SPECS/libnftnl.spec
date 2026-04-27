Name:           libnftnl
Version:        1.3.1
Release:        1%{?dist}
Summary:        The libnftnl library provides an API for managing netfilter firewall rules
Summary(ru):    Библиотека libnftnl предоставляет API для управления правилами брандмауэра netfilter

License:        GPL-2.0-or-later
URL:            http://netfilter.org/projects/libnftnl
Source0:        https://netfilter.org/projects/libnftnl/files/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libmnl)

%description
The libnftnl library provides a low-level API for managing nftables objects and
rules. It enables applications to create, modify, and delete nftables rules
programmatically, which is useful for network software developers and firewall
administrators.

%description -l ru
Библиотека libnftnl предоставляет низкоуровневый API для управления объектами и
правилами nftables. Она позволяет программно создавать, изменять и удалять правила
nftables, что полезно разработчикам сетевых приложений и администраторам систем
безопасности.

%package devel
Summary:        Development files for the libnftnl library
Summary(ru):    Файлы разработки для библиотеки libnftnl
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains the headers and development files needed to build
applications that use libnftnl.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы и файлы разработки, необходимые для сборки
приложений, использующих libnftnl.

%prep
%autosetup -n %{name}-%{version}

%build
%configure \
    --disable-static \
    --disable-silent-rules
%make_build

%install
%make_install

%check
%make_build check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
# RU: Разделяемая библиотека — ставим корректные атрибуты исполняемости.
# EN: Shared library — ensure proper executable attributes.
%attr(0755,root,root) %{_libdir}/*.so.*

%files devel
%{_includedir}/%{name}
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
