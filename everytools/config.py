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

