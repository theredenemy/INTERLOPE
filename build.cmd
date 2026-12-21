waf configure -T release --prefix=out/portal --build-games=portal --enable-opus
waf build -p -v && waf install
pause