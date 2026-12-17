Import('env')
def low_memory(environment,node):
    flags=list(environment.get('CXXFLAGS',[]))+['--param=ggc-min-expand=20','--param=ggc-min-heapsize=4096']
    return environment.Object(node,CXXFLAGS=flags)
env.AddBuildMiddleware(low_memory,'*luma2.cpp')
