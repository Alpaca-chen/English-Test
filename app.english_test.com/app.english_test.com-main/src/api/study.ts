import { request } from '@/utils/request'
import { config } from '@/config/env'

export interface VocabularyWord {
    id: number
    word: string
    pronunciation: string
    meaning: string
    example: string
}

export interface StudyPlan {
    id: number
    user_id: number
    daily_words: number
    created_at: string
}

export const studyApi = {
    // 获取今日学习计划
    getTodayPlan: () =>
        request<StudyPlan>({
            url: `${config.BASE_API}/api/v1/study_plans/today`,
            method: 'GET'
        }),

    // 获取单词列表
    getWords: (params?: { limit?: number; offset?: number }) =>
        request<VocabularyWord[]>({
            url: `${config.BASE_API}/api/v1/vocabulary_words`,
            method: 'GET',
            data: params
        }),

    // 获取单词详情
    getWordDetail: (wordId: number) =>
        request<VocabularyWord>({
            url: `${config.BASE_API}/api/v1/vocabulary_words/${wordId}`,
            method: 'GET'
        }),

    // 记录学习记录
    recordStudy: (data: { word_id: number; is_known: boolean }) =>
        request({
            url: `${config.BASE_API}/api/v1/user_study_records`,
            method: 'POST',
            data
        }),

    // 获取用户词汇库
    getVocabularyBank: () =>
        request({
            url: `${config.BASE_API}/api/v1/user_vocabulary_banks`,
            method: 'GET'
        })
}
