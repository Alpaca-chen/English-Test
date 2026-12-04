import { request } from '@/utils/request'
import { config } from '@/config/env'

export interface UserStudyRecord {
    record_id: string
    user_id: string
    plan_id: string
    book_id: string
    word_learn_count: number
    study_date: string
    study_type: number
    study_result: number
    is_mastered: number
    is_deleted: number
    gmt_create: string
    gmt_modified: string
}

export interface CreateStudyRecordRequest {
    record_id?: string
    user_id: string
    plan_id: string
    book_id: string
    word_learn_count: number
    study_date: string
    study_type?: number
    study_result?: number
    is_mastered?: number
}

export interface UserDailyStatistics {
    stat_id: string
    user_id: string
    stat_date: string
    new_learned_words: number
    tested_words: number
    correct_count: number
    error_count: number
    book_id: string
    is_deleted: number
    gmt_create: string
    gmt_modified: string
}

export interface CreateDailyStatisticsRequest {
    stat_id?: string
    user_id: string
    stat_date: string
    new_learned_words: number
    tested_words: number
    correct_count: number
    error_count: number
    book_id: string
}

export const studyRecordApi = {
    // 创建学习记录
    createRecord: (data: CreateStudyRecordRequest) =>
        request<UserStudyRecord>({
            url: `${config.BASE_API}/api/v1/user_study_record`,
            method: 'POST',
            data
        }),

    // 获取学习记录列表
    getRecordList: (params?: { skip?: number; limit?: number }) =>
        request<{ items: UserStudyRecord[]; total: number }>({
            url: `${config.BASE_API}/api/v1/user_study_record`,
            method: 'GET',
            data: params
        }),

    // 创建每日统计
    createDailyStatistics: (data: CreateDailyStatisticsRequest) =>
        request<UserDailyStatistics>({
            url: `${config.BASE_API}/api/v1/user_daily_statistics`,
            method: 'POST',
            data
        }),

    // 获取每日统计列表
    getDailyStatisticsList: (params?: { skip?: number; limit?: number }) =>
        request<{ items: UserDailyStatistics[]; total: number }>({
            url: `${config.BASE_API}/api/v1/user_daily_statistics`,
            method: 'GET',
            data: params
        })
}

export default studyRecordApi
