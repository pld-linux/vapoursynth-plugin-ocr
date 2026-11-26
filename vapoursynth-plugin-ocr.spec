Summary:	Tesseract-based OCR plugin for Vapoursynth
Summary(pl.UTF-8):	Oparta na Tesserakcie wtyczka OCR dla programu Vapoursynth
Name:		vapoursynth-plugin-ocr
Version:	3
Release:	2
# it was vapoursynth.spec subpackage up to 54
Epoch:		1
License:	MIT
Group:		Libraries
Source0:	https://github.com/vapoursynth/vs-ocr/archive/R%{version}/vs-ocr-R%{version}.tar.gz
# Source0-md5:	2372d12d4c7061258709106cf64c6881
Patch0:		vs-ocr-git.patch
Patch1:		vs-ocr-plugindir.patch
URL:		https://github.com/vapoursynth/vs-ocr
BuildRequires:	meson
BuildRequires:	ninja >= 1.5
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	vapoursynth-devel >= 80
BuildRequires:	tesseract-devel >= 4.1.1
Requires:	vapoursynth >= 80
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Vapoursynth filter that performs optical character recognition on
video frames.

%description -l pl.UTF-8
Filtr Vapoursynth dokonujący optycznego rozpoznawania znaków w
klatkach obrazu.

%prep
%setup -q -n vs-ocr-R%{version}
%patch -P0 -p1
%patch -P1 -p1

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE docs/ocr.rst
%{py3_sitedir}/vapoursynth/plugins/libocr.so
