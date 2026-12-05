"""Pydantic数据模式"""

from .admin_user import Admin_userSchema, Admin_userCreate, Admin_userUpdate
from .app_user import App_userSchema, App_userCreate, App_userUpdate
from .daily_sentence import Daily_sentenceSchema, Daily_sentenceCreate, Daily_sentenceUpdate
from .search_history import Search_historySchema, Search_historyCreate, Search_historyUpdate
from .search_suggestion_log import Search_suggestion_logSchema, Search_suggestion_logCreate, Search_suggestion_logUpdate
from .study_plan import Study_planSchema, Study_planCreate, Study_planUpdate
from .user_daily_statistics import User_daily_statisticsSchema, User_daily_statisticsCreate, User_daily_statisticsUpdate
from .user_study_record import User_study_recordSchema, User_study_recordCreate, User_study_recordUpdate
from .user_vocabulary_bank import User_vocabulary_bankSchema, User_vocabulary_bankCreate, User_vocabulary_bankUpdate
from .vocabulary_book import Vocabulary_bookSchema, Vocabulary_bookCreate, Vocabulary_bookUpdate
from .vocabulary_word import Vocabulary_wordSchema, Vocabulary_wordCreate, Vocabulary_wordUpdate

__all__ = [
    'Admin_userSchema', 'Admin_userCreate', 'Admin_userUpdate',
    'App_userSchema', 'App_userCreate', 'App_userUpdate',
    'Daily_sentenceSchema', 'Daily_sentenceCreate', 'Daily_sentenceUpdate',
    'Search_historySchema', 'Search_historyCreate', 'Search_historyUpdate',
    'Search_suggestion_logSchema', 'Search_suggestion_logCreate', 'Search_suggestion_logUpdate',
    'Study_planSchema', 'Study_planCreate', 'Study_planUpdate',
    'User_daily_statisticsSchema', 'User_daily_statisticsCreate', 'User_daily_statisticsUpdate',
    'User_study_recordSchema', 'User_study_recordCreate', 'User_study_recordUpdate',
    'User_vocabulary_bankSchema', 'User_vocabulary_bankCreate', 'User_vocabulary_bankUpdate',
    'Vocabulary_bookSchema', 'Vocabulary_bookCreate', 'Vocabulary_bookUpdate',
    'Vocabulary_wordSchema', 'Vocabulary_wordCreate', 'Vocabulary_wordUpdate',
]
