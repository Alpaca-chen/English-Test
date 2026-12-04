import { request } from '@/utils/request'
import { config } from '@/config/env'

export interface UserVocabularyBank {
    bank_id: string
    user_id: string
    word_id: string
    book_id: string
    add_time: string
    mastery_level: number
    error_count: number
    is_deleted: number
    gmt_create: string
    gmt_modified: string
}

export interface CreateVocabularyBankRequest {
    bank_id: string
    user_id: string
    word_id: string
    book_id: string
    add_time?: string
    mastery_level?: number
    error_count?: number
}

export const vocabularyBankApi = {
    // 添加生词到生词库
    addWord: (data: CreateVocabularyBankRequest) =>
        request<UserVocabularyBank>({
            url: `${config.BASE_API}/api/v1/user_vocabulary_bank`,
            method: 'POST',
            data
        }),

    // 获取用户的生词库列表
    getList: (params?: { skip?: number; limit?: number }) =>
        request<{ items: UserVocabularyBank[]; total: number }>({
            url: `${config.BASE_API}/api/v1/user_vocabulary_bank`,
            method: 'GET',
            data: params
        }),

    // 删除生词
    deleteWord: (bankId: string) =>
        request({
            url: `${config.BASE_API}/api/v1/user_vocabulary_bank/${bankId}`,
            method: 'DELETE'
        })
}

export default vocabularyBankApi
