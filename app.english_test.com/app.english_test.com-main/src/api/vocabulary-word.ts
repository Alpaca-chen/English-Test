import { request } from '@/utils/request'
import { config } from '@/config/env'

export interface VocabularyWord {
    word_id: string
    book_id: string
    english_word: string
    phonetic_us?: string
    phonetic_uk?: string
    chinese_meaning: string
    word_image?: string
    example_sentence?: string
    example_translation?: string
    word_type?: string
    word_root?: string
    english_derivative?: string
    study_count: number
    is_deleted: number
    gmt_create: string
    gmt_modified: string
}

export const vocabularyWordApi = {
    // 获取词书中的单词列表
    getWordsByBook: (bookId: string, params?: { skip?: number; limit?: number }) =>
        request<any>({
            url: `${config.BASE_API}/api/v1/vocabulary_word/book/${bookId}`,
            method: 'GET',
            data: params
        }),

    // 获取单词详情
    getDetail: (wordId: string) =>
        request<VocabularyWord>({
            url: `${config.BASE_API}/api/v1/vocabulary_word/${wordId}`,
            method: 'GET'
        })
}

export default vocabularyWordApi
