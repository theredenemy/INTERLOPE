waf configure -T release --msvc_version="msvc 15.9" --prefix=out/portal --build-games=portal --enable-opus --32bits
waf build -p -v && waf install
pause