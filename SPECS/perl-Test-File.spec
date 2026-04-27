Name:           perl-Test-File
Version:        1.993
Release:        1%{?dist}
Summary:        Testing file and directory attributes in Perl
Summary(ru):    Тестирование файлов и каталогов в Perl

License:        Artistic-2.0
URL:            https://metacpan.org/pod/Test::File
Source0:        https://cpan.metacpan.org/authors/id/B/BD/BDFOY/Test-File-1.993.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
# RU: Зависимость для тестов.
# EN: Dependency for tests.
BuildRequires:  perl(Test::utf8) >= 1.02

Requires:       perl
Requires:       perl(:MODULE_COMPAT_%(eval "`perl -V:version`"; echo $version))

%description
Test::File provides a collection of Test::Builder helpers for checking file and
directory attributes in unit tests, such as existence, readability, size, and
content-related assertions.

%description -l ru
Test::File предоставляет набор функций на базе Test::Builder для проверки
файлов и каталогов в тестах: существование, атрибуты доступа, размер, а также
проверки содержимого.

%prep
%setup -q -n Test-File-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 1.993-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
