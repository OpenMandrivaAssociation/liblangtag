%define _disable_rebuild_configure 1
# Extension modules are libtool -module plugins. They pick up liblangtag
# symbols when the library dlopens them.
%global _disable_ld_no_undefined 1

%define major	1
%define libname	%mklibname langtag %{major}
%define devname	%mklibname langtag -d

Summary:	An interface library to access tags for identifying languages
Name:		liblangtag
Version:	0.6.8
Release:	1
Group:		System/Internationalization
License:	LGPLv3+
Url:		https://gitlab.com/tagoh/liblangtag
Source0:	https://gitlab.com/tagoh/liblangtag/-/releases/%{version}/downloads/%{name}-%{version}.tar.bz2

BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	gtk-doc
BuildRequires:	libtool
BuildRequires:	pkgconfig(libxml-2.0)
BuildRequires:	pkgconfig(gobject-introspection-1.0)

%description
%{name} is an interface library to access tags for identifying
languages.

Features:
* several subtag registry database supports:
  - language
  - extlang
  - script
  - region
  - variant
  - extension
  - grandfathered
  - redundant
* handling of the language tags
  - parser
  - matching
  - canonicalizing

%package -n %{libname}
Summary:	An interface library to access tags for identifying languages
Group:		System/Libraries

%description -n %{libname}
%{name} is an interface library to access tags for identifying
languages.

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{version}-%{release}

%description -n %{devname}
This package contains libraries and header files for
developing applications that use %{name}.

%prep
%setup -q

%build
%configure \
	--enable-shared \
	--disable-introspection

%make

%install
%makeinstall_std

%files -n %{libname}
%doc AUTHORS COPYING NEWS README
%{_libdir}/%{name}.so.%{major}*
%{_libdir}/%{name}/*.so
%{_datadir}/%{name}

%files -n %{devname}
%doc COPYING
%doc %{_datadir}/gtk-doc/html/%{name}
%{_includedir}/%{name}
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

