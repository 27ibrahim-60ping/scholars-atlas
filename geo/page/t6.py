import re
h=open('vec_test.html').read()
h2=re.sub(r'<image[^>]*/>','',h)
open('v_noimg.html','w').write(h2)
