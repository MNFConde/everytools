#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
DLL加载器模块
DLL loader module
"""

import os
import ctypes
from typing import Union, Optional, Dict, Any

from ..exceptions import DLLNotFoundError, raise_for_error_code
from .download import download_sdk_dll, get_architecture
from .singleton_pattern import singleton

from ..config import Version, DLL_VERSION_FUNC_TYPE

# 单例模式，保证只有一个DLL加载器实例
@singleton
class DLLLoader:
    """Everything SDK DLL加载和管理类"""

    def __init__(self, machine: Optional[int] = None):
        """初始化DLL加载器

        Args:
            machine: 系统架构(32或64)，如果不指定，将自动检测
        """
        self.machine = machine if machine is not None else get_architecture()
        self.everything_dll = self._load_dll()

        # 获取版本信息
        self.version = Version(
            self.everything_dll.Everything_GetMajorVersion(),
            self.everything_dll.Everything_GetMinorVersion(),
            self.everything_dll.Everything_GetRevision(),
            self.everything_dll.Everything_GetBuildNumber(),
        )
        
        # 加载 dll 函数
        self._setup_function_types()

    def _load_dll(self) -> Any:
        """加载Everything DLL

        Returns:
            加载的DLL对象

        Raises:
            DLLNotFoundError: 如果DLL无法加载
        """
        # 确定DLL路径
        if self.machine == 64:
            dll_name = "Everything64.dll"
        else:
            dll_name = "Everything32.dll"

        dll_dir = os.path.join(
            os.path.abspath(os.path.dirname(os.path.dirname(__file__))), "dll"
        )
        dll_path = os.path.join(dll_dir, dll_name)

        # 如果DLL不存在，尝试下载
        if not os.path.exists(dll_path):
            try:
                download_sdk_dll(dll_dir)
            except Exception as e:
                raise DLLNotFoundError(f"无法下载Everything DLL: {str(e)}")

        # 尝试加载DLL
        try:
            return ctypes.WinDLL(dll_path)
        except Exception as e:
            raise DLLNotFoundError(f"无法加载Everything DLL: {str(e)}")
    
    def check_error(self) -> None:
        """检查并处理错误代码

        Raises:
            相应的异常类型
        """
        error_code = self.everything_dll.Everything_GetLastError()
        raise_for_error_code(error_code)

    def is_db_loaded(self) -> bool:
        """检查Everything数据库是否已加载

        Returns:
            布尔值表示数据库是否已加载
        """
        return bool(self.everything_dll.Everything_IsDBLoaded())

    def is_admin(self) -> bool:
        """检查Everything是否以管理员身份运行

        Returns:
            布尔值表示是否为管理员
        """
        return bool(self.everything_dll.Everything_IsAdmin())

    def _setup_function_types(self) -> None:
        """设置DLL函数的参数和返回类型"""
        # 设置获取结果的函数类型
        from ..config import args_input, args_output
        func_config = DLL_VERSION_FUNC_TYPE.get(self.version)
        
        if not func_config:
            raise ValueError("该版本尚未支持！")
        
        for _, func_records in func_config.items():
            for func_name, func_args in func_records.items():
                # for func_name, func_args in func_set.items():
                    if not hasattr(self.everything_dll, func_name):
                        # 这里日后加日志类可以输出
                        continue
                    func = getattr(self.everything_dll, func_name)
                    
                    func.argtypes = func_args[args_input]
                    func.restype  = func_args[args_output]
