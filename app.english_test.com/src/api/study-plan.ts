import { request } from '@/utils/request'
import { config } from '@/config/env'

export interface StudyPlan {
    plan_id: string
    user_id: string
    plan_name: string
    book_id: string
    word_count: number
    daily_words: number
    learned_words: number
    is_active: number
    start_date: string | null
    end_date: string | null
    plan_status: number
    is_deleted: number
    gmt_create: string
    gmt_modified: string
}

export interface CreateStudyPlanRequest {
    plan_id: string
    user_id: string
    plan_name: string
    book_id: string
    word_count: number
    daily_words: number
    learned_words?: number
    is_active?: number
    start_date?: string
    end_date?: string
    plan_status?: number
}

export interface UpdateStudyPlanRequest {
    book_id?: string
    daily_words?: number
    learned_words?: number
    is_active?: number
    plan_status?: number
}

export const studyPlanApi = {
    // 创建学习计划
    create: (data: CreateStudyPlanRequest) =>
        request<StudyPlan>({
            url: `${config.BASE_API}/api/v1/study_plan`,
            method: 'POST',
            data
        }),

    // 获取学习计划列表
    getList: (params?: { skip?: number; limit?: number }) =>
        request<{ items: StudyPlan[]; total: number }>({
            url: `${config.BASE_API}/api/v1/study_plan`,
            method: 'GET',
            data: params
        }),

    // 获取学习计划详情
    getDetail: (planId: string) =>
        request<StudyPlan>({
            url: `${config.BASE_API}/api/v1/study_plan/${planId}`,
            method: 'GET'
        }),

    // 更新学习计划
    update: (planId: string, data: UpdateStudyPlanRequest) =>
        request<StudyPlan>({
            url: `${config.BASE_API}/api/v1/study_plan/${planId}`,
            method: 'PUT',
            data
        }),

    // 删除学习计划
    delete: (planId: string) =>
        request({
            url: `${config.BASE_API}/api/v1/study_plan/${planId}`,
            method: 'DELETE'
        })
}

export default studyPlanApi
