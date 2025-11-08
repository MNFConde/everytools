'''
使用元类来负责对接各个版本的 everything SDK Api，在 config 的 DLL_VERSION_FUNC_TYPE 中配置了哪些 函数就有哪些 Api，名字则是去掉开头前缀
'''
from ..config import DLL_VERSION_FUNC_TYPE, args_input, args_output
from dll_loader import DLLLoader

class EverythingApiMeta(type):
    def __new__(cls, name, bases, attrs, dll_attr_name: str = "everything_dll", func2method: callable = None):
        attrs[dll_attr_name] = DLLLoader()
        func_config = DLL_VERSION_FUNC_TYPE[
            attrs[dll_attr_name].version,
        ]
        dll_func_name_to_method_name = func2method if func2method != None else  cls._make_method_name
        for _, func_records in func_config.items():
            for func_name, _ in func_records.items():
                attrs[
                    dll_func_name_to_method_name(func_name)
                ] = getattr(attrs[dll_attr_name], func_name)
                
        pass
    
    @staticmethod
    def _make_method_name(dll_func_name: str):
        '''
        去掉前缀，如
            v1.4 SDK：
                Everything_GetRunCountFromFileName  --> GetRunCountFromFileName
            
            v1.5 SDK：
                Everything3_GetRunCountFromFilename --> GetRunCountFromFilename
            
        '''
        return dll_func_name.split('-')[-1]
    
class EverythingApi(metaclass = EverythingApiMeta):
    pass