import { request } from '@/utils/request'
import { config } from '@/config/env'

export interface VocabularyBook {
    book_id: string
    book_name: string
    cover_image: string | null
    word_count: number
    study_count: number
    status: number
    is_deleted: number
    gmt_create: string
    gmt_modified: string
}

export const vocabularyBookApi = {
    // 获取词书列表（分页）
    getList: (params?: { skip?: number; limit?: number }) =>
        request<any>({
            url: `${config.BASE_API}/api/v1/vocabulary_book`,
            method: 'GET',
            data: params
        }),

    // 获取词书详情
    getDetail: (bookId: string) =>
        request<VocabularyBook>({
            url: `${config.BASE_API}/api/v1/vocabulary_book/${bookId}`,
            method: 'GET'
        })
}

export default vocabularyBookApi
