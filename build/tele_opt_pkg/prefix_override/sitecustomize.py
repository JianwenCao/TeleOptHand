import sys
if sys.prefix == '/home/jianwen/miniconda3/envs/isaac':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jianwen/code/mirror/install/tele_opt_pkg'
