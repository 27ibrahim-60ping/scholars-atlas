import json,re
h=open('vec_test.html').read()
# collect top-level elements roughly: split by tags
# remove rivers group content
i=h.find('<g fill="none" stroke="#5f7472"')
j=h.find('</g>',i)
norivers=h[:i]+h[j+4:]
open('v_noriv.html','w').write(norivers)
onlyriv='<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600.0 780" width="3200.0" height="1560"><rect width="1600" height="780" fill="white"/>'+h[i:j+4].replace('#5f7472','#000000')+'</svg></body></html>'
open('v_riv.html','w').write(onlyriv)
# land strokes only: defs + coast strokes
