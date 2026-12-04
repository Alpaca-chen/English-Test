"""数据库模型"""

# 导入所有模型以确保它们被注册到Base中
from .admin_user import AdminUser, Admin_user
from .app_user import AppUser, App_user
from .daily_sentence import DailySentence, Daily_sentence
from .search_history import SearchHistory, Search_history
from .search_suggestion_log import SearchSuggestionLog, Search_suggestion_log
from .study_plan import StudyPlan, Study_plan
from .user_daily_statistics import UserDailyStatistics, User_daily_statistics
from .user_study_record import UserStudyRecord, User_study_record
from .user_vocabulary_bank import UserVocabularyBank, User_vocabulary_bank
from .vocabulary_book import VocabularyBook, Vocabulary_book
from .vocabulary_word import VocabularyWord, Vocabulary_word

__all__ = [
    'AdminUser',
    'Admin_user',
    'AppUser',
    'App_user',
    'DailySentence',
    'Daily_sentence',
    'SearchHistory',
    'Search_history',
    'SearchSuggestionLog',
    'Search_suggestion_log',
    'StudyPlan',
    'Study_plan',
    'UserDailyStatistics',
    'User_daily_statistics',
    'UserStudyRecord',
    'User_study_record',
    'UserVocabularyBank',
    'User_vocabulary_bank',
    'VocabularyBook',
    'Vocabulary_book',
    'VocabularyWord',
    'Vocabulary_word',
]
