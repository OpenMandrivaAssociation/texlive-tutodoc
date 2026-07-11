%global tl_name tutodoc
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.7.1
Release:	%{tl_revision}.1
Summary:	Typeset tutorial-like documentations
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/tutodoc
License:	gpl3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tutodoc.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/tutodoc.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides some macros to write documentation of LaTeX
packages in a tutorial style.

