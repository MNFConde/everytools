#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
@Author  : Jan Yang
@software: PyCharm Community Edition
@Email : yang.jiada@foxmail.com
"""
import ctypes
import datetime
import struct
from .utils.singleton_pattern import singleton

# 排序状态映射
EVERYTHING_SORT_NAME_ASCENDING = 1
EVERYTHING_SORT_NAME_DESCENDING = 2
EVERYTHING_SORT_PATH_ASCENDING = 3
EVERYTHING_SORT_PATH_DESCENDING = 4
EVERYTHING_SORT_SIZE_ASCENDING = 5
EVERYTHING_SORT_SIZE_DESCENDING = 6
EVERYTHING_SORT_EXTENSION_ASCENDING = 7
EVERYTHING_SORT_EXTENSION_DESCENDING = 8
EVERYTHING_SORT_TYPE_NAME_ASCENDING = 9
EVERYTHING_SORT_TYPE_NAME_DESCENDING = 10
EVERYTHING_SORT_DATE_CREATED_ASCENDING = 11
EVERYTHING_SORT_DATE_CREATED_DESCENDING = 12
EVERYTHING_SORT_DATE_MODIFIED_ASCENDING = 13
EVERYTHING_SORT_DATE_MODIFIED_DESCENDING = 14
EVERYTHING_SORT_ATTRIBUTES_ASCENDING = 15
EVERYTHING_SORT_ATTRIBUTES_DESCENDING = 16
EVERYTHING_SORT_FILE_LIST_FILENAME_ASCENDING = 17
EVERYTHING_SORT_FILE_LIST_FILENAME_DESCENDING = 18
EVERYTHING_SORT_RUN_COUNT_ASCENDING = 19
EVERYTHING_SORT_RUN_COUNT_DESCENDING = 20
EVERYTHING_SORT_DATE_RECENTLY_CHANGED_ASCENDING = 21
EVERYTHING_SORT_DATE_RECENTLY_CHANGED_DESCENDING = 22
EVERYTHING_SORT_DATE_ACCESSED_ASCENDING = 23
EVERYTHING_SORT_DATE_ACCESSED_DESCENDING = 24
EVERYTHING_SORT_DATE_RUN_ASCENDING = 25
EVERYTHING_SORT_DATE_RUN_DESCENDING = 26

class Version:
    def __init__(
            self, 
            major_version: int = 1,
            minor_version: int = 0,
            revision:      int = 0,
            build_number:  int = 0,
        ):
        self.major = major_version
        self.minor = minor_version
        self.revision = revision
        self.build_number = build_number
    
    def __str__(self) -> str:
        return "{}.{}.{}".format(
            self.major,
            self.minor,
            self.revision,
            self.build_number,
        )
    
    def __ge__(self, other) -> bool:
        if not isinstance(other, Version):
            raise TypeError
        if self.major != other.major:
            return self.major >= other.major
        elif self.minor != other.minor:
            return self.minor >= other.minor
        elif self.revision != other.revision:
            return self.revision >= other.revision
        return self.build_number >= other.build_number
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Version):
            raise TypeError
        
        if self.major != other.major:
            return False
        elif self.minor != other.minor:
            return False
        
        return True
    
    def __hash__(self):
        return hash((self.major, self.minor))
    
    def all_equal(self, other) -> bool:
        if not isinstance(other, Version):
            raise TypeError
            
        if (not self == other):
            return False
        
        elif self.revision != other.revision:
            return False
        
        elif self.build_number != other.build_number:
            return False
        
        return True

result_func = 0,
async_func  = 1,
string_func = 2,
path_func  = 3,
file_func = 4,
history_func = 5,
callback_func = 6,

args_input  = 0,
args_output = 1,


res_func_args = {
    args_input: (
        ctypes.c_int,
        ctypes.POINTER(ctypes.c_ulonglong),
    ),
    args_output: None,
}

str_func_args = {
    args_input: (
        ctypes.c_int,
    ),
    args_output: ctypes.c_wchar_p,
}


DLL_VERSION_FUNC_TYPE = {
    Version(1, 4): {
        result_func: {
            "Everything_GetResultDateCreated"        : res_func_args,
            "Everything_GetResultDateModified"       : res_func_args,
            "Everything_GetResultDateAccessed"       : res_func_args,
            "Everything_GetResultDateRun"            : res_func_args,
            "Everything_GetResultDateRecentlyChanged": res_func_args,
            "Everything_GetResultSize"               : res_func_args,
        },
        async_func: {
            "Everything_IsQueryReply": {
                args_input: (
                    ctypes.c_uint,
                    ctypes.c_ulonglong,
                    ctypes.c_ulonglong,
                    ctypes.c_ulong,
                ),
                args_output: ctypes.c_bool,
            },
        },
        string_func: {
            "Everything_GetResultFileNameW": str_func_args,
            "Everything_GetResultPathW": str_func_args,
            "Everything_GetResultExtensionW": str_func_args,
            "Everything_GetResultHighlightedFileNameW": str_func_args,
            "Everything_GetResultHighlightedPathW": str_func_args,
            "Everything_GetResultHighlightedFullPathAndFileNameW": str_func_args,
            "Everything_GetSearchW": {
                args_input: (),
                args_output: ctypes.c_wchar_p,
            },
        },
        path_func: {
            "Everything_GetResultFullPathNameW": {
                args_input: (
                    ctypes.c_int,
                ),
                args_output: ctypes.c_wchar_p,
            },
        },
        file_func: {
            "Everything_GetResultFileListFileNameW": {
                args_input: (ctypes.c_int, ),
                args_output: ctypes.c_wchar_p,
            },
        },
        history_func: {
            "Everything_GetRunCountFromFileNameW": {
                args_input: (
                    ctypes.c_wchar_p,
                ),
                args_output: ctypes.c_ulong,
            },
            "Everything_SetRunCountFromFileNameW": {
                args_input: (
                    ctypes.c_wchar_p,
                    ctypes.c_ulong,
                ),
                args_output: ctypes.c_bool,
            },
            "Everything_IncRunCountFromFileNameW": {
                args_input: (ctypes.c_wchar_p,),
                args_output: ctypes.c_ulong,
            },
        },
        callback_func: {
            "Everything_SetReplyWindow": {
                args_input: (ctypes.c_void_p, ),
                args_output: None,
            },
            "Everything_SetReplyID": {
                args_input: (ctypes.c_ulong, ),
                args_output: ctypes.c_void_p,
            },
            "Everything_GetReplyWindow": {
                args_input: (),
                args_output: ctypes.c_void_p,
            },
            "Everything_GetReplyID": {
                args_input: (),
                args_output: ctypes.c_ulong,
            }
        }
    },
}

@singleton
class DllVersionConfig:
    def __init__(self):
        self.dll_config = DLL_VERSION_FUNC_TYPE
    
    def get_version_config(self, dll_version: Version):
        return self.dll_config[dll_version]