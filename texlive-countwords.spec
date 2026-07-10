%global tl_name countwords
%global tl_revision 78714

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.1
Release:	%{tl_revision}.1
Summary:	Exact word counts, stored in LaTeX counters, using Lua
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/countwords
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/countwords.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/countwords.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/countwords.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a simple package for generating exact wordcounts in LaTeX
projects. It counts words, storing the value in a standard LaTeX
counter, which can then be printed in the normal way. Word counting can
be paused and resumed, so you can skip certain environments like
mathematics, and multiple word counts can happen in parallel (you could
keep separate global and per-chapter counts, for example). The word
counting engine itself is pulled from https://gist.github.com/phi-
gamma/2622252 .

