import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/what/ws00_helloworld/src/install/pkg02_helloworld_py'
