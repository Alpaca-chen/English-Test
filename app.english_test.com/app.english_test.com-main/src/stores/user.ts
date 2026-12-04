import { defineStore } from 'pinia'

interface UserInfo {
  id: string
  nickname: string
  avatar: string
}

interface CurrentBook {
  book_id: string
  book_name: string
  cover_image: string | null
  word_count: number
}

interface UserState {
  userInfo: UserInfo | null
  token: string | null
  currentBook: CurrentBook | null
}

export const useUserStore = defineStore('user', {
  state: (): UserState => ({
    userInfo: null,
    token: null,
    currentBook: null
  }),
  actions: {
    setUserInfo(userInfo: UserInfo | null) {
      this.userInfo = userInfo
    },
    setToken(token: string) {
      this.token = token
    },
    setCurrentBook(book: CurrentBook | null) {
      this.currentBook = book
    },
    logout() {
      this.userInfo = null
      this.token = null
      this.currentBook = null
    }
  }
}) 