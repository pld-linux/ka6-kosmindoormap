#
# Conditional build:
%bcond_with	tests		# build with tests
%define		kdeappsver	26.12.0
%define		kframever	5.94.0
%define		qtver		5.15.2
%define		kaname		kosmindoormap
Summary:	A library for rendering multi-level OSM indoor maps
Name:		ka6-%{kaname}
Version:	26.12.0
Release:	1
License:	GPL v2+/LGPL v2.1+
Group:		X11/Libraries
Source0:	https://download.kde.org/stable/release-service/%{kdeappsver}/src/%{kaname}-%{version}.tar.xz
# Source0-md5:	e23b61dbeea332115cc11845fa255204
URL:		https://community.kde.org/
BuildRequires:	Qt6Gui-devel
BuildRequires:	Qt6Network-devel >= 5.15.2
BuildRequires:	Qt6Qml-devel >= 5.15.2
BuildRequires:	Qt6Quick-devel
BuildRequires:	Qt6Widgets-devel
BuildRequires:	bison
BuildRequires:	flex
BuildRequires:	gettext-devel
BuildRequires:	ka6-kopeninghours-devel >= %{kdeappsver}
BuildRequires:	ka6-kpublictransport-devel >= %{kdeappsver}
BuildRequires:	kf6-extra-cmake-modules >= 5.89
BuildRequires:	kf6-ki18n-devel
BuildRequires:	ninja
BuildRequires:	protobuf-devel
BuildRequires:	qt6-build >= %{qtver}
BuildRequires:	rpmbuild(macros) >= 1.605
BuildRequires:	shared-mime-info
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRequires:	zlib-devel
%requires_eq_to Qt6Core Qt6Core-devel
Obsoletes:	ka5-%{kaname} < %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A library and QML component for rendering multi-level OSM indoor maps
of for example a (large) train station.

## Features

User facing:
- Floor-level separation of OSM data and inter-floor navigation using
  stairs, escalators or elevators.
- Information model for showing details about a selected amenity.
- Support for identifying railway platforms or airport gates in the
  map data.
- Integration with KPublicTransport line meta-data to show line icons
  for railway platforms.
- Integration with KPublicTransport rental vehicle data to show
  availability of rental bikes.
- Integration with KPublicTransport realtime equipment
  (elevators/escalators/etc) status information.

Technical:
- QPainter and QML integration interface.
- Declarative styling using MapCSS.
- Picking support for implementing interaction with map elements.
- Support for externally provided overlay elements.
- Based on OSM raw data tiles from maps.kde.org.
- Pre-loading and caching API for offline support in applications.

%description -l pl.UTF-8
Biblioteka i komponent QML do renderowania wielopoziomowych
wewnętrznych map OSM. Np. (dużej) stacji kolejowej.

## Właściwości

Dotyczące użytkownika:
- Separacja pięter w danych OSM i nawigacja między nimi przy użyciu
  schodów, wind, itp.
- Model informacji do pokazywania szczegółów na temat wybranego
  obiektu.
- Wsparcie dla identyfikacji peronów na stacjach kolejowych i bram na
  lotniskach w danych map.
- Integracja z liniami metadanych KPublicTransport aby pokazywać
  ikonki linii kolejowych na peronach.
- Integracja z KPublicTransport, aby pokazać możliwość wynajęcia
  rowerów i innych pojazdów.
- Integracja z KPublicTransport, aby pokazać status w czasie
  rzeczywistym wind, itp. sprzętu.

Techniczne:
- Integracja z interfejsami QPainter i QML.
- Stylowanie używając MapCSS.
- Wsparcie dla wybierania do implementacji interakcji z elementami
  map.
- Bazowanie na surowych danych OSM z maps.kde.org.
- API pamięci podręcznej dla wsparcia trybu offline w aplikacjach.

%package devel
Summary:	Header files for %{kaname} development
Summary(pl.UTF-8):	Pliki nagłówkowe dla programistów używających %{kaname}
Group:		X11/Development/Libraries
Requires:	%{name} = %{version}-%{release}
Obsoletes:	ka5-%{kaname}-devel < %{version}

%description devel
Header files for %{kaname} development.

%description devel -l pl.UTF-8
Pliki nagłówkowe dla programistów używających %{kaname}.

%prep
%setup -q -n %{kaname}-%{version}

%build
%cmake \
	-B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_DOCBUNDLEDIR=%{_kdedocdir} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON
%ninja_build -C build

%if %{with tests}
ctest --test-dir build
%endif


%install
rm -rf $RPM_BUILD_ROOT
%ninja_install -C build

%find_lang %{kaname} --all-name --with-kde

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files -f %{kaname}.lang
%defattr(644,root,root,755)
%doc README.md
%ghost %{_libdir}/libKOSM.so.1
%{_libdir}/libKOSM.so.*.*
%ghost %{_libdir}/libKOSMIndoorMap.so.1
%{_libdir}/libKOSMIndoorMap.so.*.*
%dir %{_libdir}/qt6/qml/org/kde/kosmindoormap
%{_libdir}/qt6/qml/org/kde/kosmindoormap/IndoorMap.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/IndoorMapAttributionLabel.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/IndoorMapScale.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/IndoorMapView.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kde-qmlmodule.version
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kosmindoormapquickplugin.qmltypes
%dir %{_libdir}/qt6/qml/org/kde/kosmindoormap/kpublictransport
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kpublictransport/kde-qmlmodule.version
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kpublictransport/kosmindoormap_kpublictransport_integration_plugin.qmltypes
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kpublictransport/PlatformDialog.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kpublictransport/libkosmindoormap_kpublictransport_integration_plugin.so
%{_libdir}/qt6/qml/org/kde/kosmindoormap/kpublictransport/qmldir
%{_libdir}/qt6/qml/org/kde/kosmindoormap/libkosmindoormapquickplugin.so
%{_libdir}/qt6/qml/org/kde/kosmindoormap/qmldir
%dir %{_libdir}/qt6/qml/org/kde/osm
%dir %{_libdir}/qt6/qml/org/kde/osm/editorcontroller
%{_libdir}/qt6/qml/org/kde/osm/editorcontroller/kde-qmlmodule.version
%{_libdir}/qt6/qml/org/kde/osm/editorcontroller/kosmeditorcontrollerplugin.qmltypes
%{_libdir}/qt6/qml/org/kde/osm/editorcontroller/libkosmeditorcontrollerplugin.so
%{_libdir}/qt6/qml/org/kde/osm/editorcontroller/qmldir
%{_datadir}/qlogging-categories6/org_kde_kosmindoormap.categories
%ghost %{_libdir}/libKOSMIndoorRouting.so.?
%{_libdir}/libKOSMIndoorRouting.so.*.*
%{_libdir}/qt6/qml/org/kde/kosmindoormap/AmenityListDelegate.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/AmenitySearchDialog.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/FloorLevelSelector.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/IndoorMapInfoSheet.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/OSMElementInformationDialog.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/OSMElementInformationDialogAddressDelegate.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/OSMElementInformationDialogImageDelegate.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/OSMElementInformationDialogLinkDelegate.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/OSMElementInformationDialogOpeningHoursDelegate.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/OSMElementInformationDialogStringDelegate.qml
%{_libdir}/qt6/qml/org/kde/kosmindoormap/RoomSearchDialog.qml
%dir %{_libdir}/qt6/qml/org/kde/kosmindoorrouting
%{_libdir}/qt6/qml/org/kde/kosmindoorrouting/kde-qmlmodule.version
%{_libdir}/qt6/qml/org/kde/kosmindoorrouting/kosmindoorroutingquickplugin.qmltypes
%{_libdir}/qt6/qml/org/kde/kosmindoorrouting/libkosmindoorroutingquickplugin.so
%{_libdir}/qt6/qml/org/kde/kosmindoorrouting/qmldir

%files devel
%defattr(644,root,root,755)
%{_includedir}/KOSM
%{_includedir}/KOSMIndoorMap
%{_includedir}/kosm
%{_includedir}/kosmindoormap
%{_includedir}/kosmindoormap_version.h
%{_includedir}/KOSMIndoorRouting
%{_includedir}/kosmindoorrouting
%{_libdir}/cmake/KOSMIndoorMap
%{_libdir}/libKOSM.so
%{_libdir}/libKOSMIndoorMap.so
%{_libdir}/libKOSMIndoorRouting.so
%{_libdir}/qt6/metatypes/qt6kosmindoormap_metatypes.json
%{_libdir}/qt6/metatypes/qt6kosmindoorrouting_metatypes.json
