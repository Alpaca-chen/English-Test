/*
 Navicat Premium Dump SQL

 Source Server         : localhost
 Source Server Type    : MySQL
 Source Server Version : 80026 (8.0.26)
 Source Host           : localhost:3306
 Source Schema         : word_learning_app

 Target Server Type    : MySQL
 Target Server Version : 80026 (8.0.26)
 File Encoding         : 65001

 Date: 29/12/2025 17:36:02
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for admin_user
-- ----------------------------
DROP TABLE IF EXISTS `admin_user`;
CREATE TABLE `admin_user`  (
  `admin_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '管理员唯一ID',
  `username` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '管理员登录账号',
  `password_hash` varchar(255) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '加密后的密码',
  `real_name` varchar(30) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '管理员真实姓名',
  `status` tinyint NOT NULL DEFAULT 1 COMMENT '账号状态：1-正常 2-禁用',
  `is_deleted` tinyint(1) NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`admin_id`) USING BTREE,
  UNIQUE INDEX `uk_admin_id`(`admin_id` ASC) USING BTREE,
  UNIQUE INDEX `uk_username`(`username` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '管理员用户表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for app_user
-- ----------------------------
DROP TABLE IF EXISTS `app_user`;
CREATE TABLE `app_user`  (
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户唯一ID',
  `nickname` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户昵称',
  `avatar_url` varchar(500) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '用户头像URL',
  `gender` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '性别：0-未知 1-男 2-女',
  `wx_openid` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '微信openid',
  `phone_number` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '用户手机号',
  `total_learned_words` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '总学习单词数',
  `user_status` tinyint UNSIGNED NOT NULL DEFAULT 1 COMMENT '用户状态：1-正常 2-禁用',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `register_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '注册时间',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`user_id`) USING BTREE,
  UNIQUE INDEX `uk_user_id`(`user_id` ASC) USING BTREE,
  UNIQUE INDEX `uk_wx_openid`(`wx_openid` ASC) USING BTREE,
  UNIQUE INDEX `uk_phone_number`(`phone_number` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '小程序用户表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for daily_sentence
-- ----------------------------
DROP TABLE IF EXISTS `daily_sentence`;
CREATE TABLE `daily_sentence`  (
  `sentence_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '每日一句唯一ID',
  `english_text` text CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '英文句子',
  `chinese_translation` text CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '中文翻译',
  `sentence_date` date NOT NULL COMMENT '句子对应日期',
  `is_published` tinyint UNSIGNED NOT NULL DEFAULT 1 COMMENT '发布状态：0-未发布 1-已发布',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `create_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `update_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`sentence_id`) USING BTREE,
  UNIQUE INDEX `uk_sentence_id`(`sentence_id` ASC) USING BTREE,
  UNIQUE INDEX `uk_sentence_date`(`sentence_date` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '每日一句表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for search_history
-- ----------------------------
DROP TABLE IF EXISTS `search_history`;
CREATE TABLE `search_history`  (
  `search_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '搜索记录唯一ID',
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户ID',
  `is_from_suggestion` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '是否来自联想词：0-否 1-是',
  `suggested_word_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '联想词ID',
  `search_result_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '搜索结果数量',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`search_id`) USING BTREE,
  UNIQUE INDEX `uk_search_id`(`search_id` ASC) USING BTREE,
  INDEX `idx_user_id`(`user_id` ASC) USING BTREE,
  INDEX `idx_suggested_word_id`(`suggested_word_id` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '搜索记录表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for search_suggestion_log
-- ----------------------------
DROP TABLE IF EXISTS `search_suggestion_log`;
CREATE TABLE `search_suggestion_log`  (
  `log_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '联想记录唯一ID',
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户ID',
  `word_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '单词ID',
  `input_keyword` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户输入的搜索词',
  `suggested_word` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '系统推荐的联想词',
  `suggestion_rank` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '联想词在列表中的位置（1-5）',
  `is_clicked` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '用户是否点击：0-否 1-是',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`log_id` DESC) USING BTREE,
  UNIQUE INDEX `uk_log_id`(`log_id` ASC) USING BTREE,
  INDEX `idx_user_id`(`user_id` ASC) USING BTREE,
  INDEX `idx_input_keyword`(`input_keyword` ASC) USING BTREE,
  INDEX `idx_suggested_word`(`suggested_word` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '搜索联想词记录表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for study_plan
-- ----------------------------
DROP TABLE IF EXISTS `study_plan`;
CREATE TABLE `study_plan`  (
  `plan_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '学习计划唯一ID',
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户ID',
  `plan_name` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '计划名称',
  `book_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '关联词书ID',
  `word_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '词书单词总数量',
  `daily_words` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '每日学习单词数',
  `learned_words` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '已学单词数',
  `is_active` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '是否激活：0-否 1-是',
  `start_date` date NULL DEFAULT NULL COMMENT '开始日期',
  `end_date` date NULL DEFAULT NULL COMMENT '结束日期',
  `plan_status` tinyint UNSIGNED NOT NULL DEFAULT 1 COMMENT '计划状态：1-进行中 2-已完成 3-已暂停',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`plan_id`) USING BTREE,
  UNIQUE INDEX `uk_plan_id`(`plan_id` ASC) USING BTREE,
  INDEX `idx_user_id`(`user_id` ASC) USING BTREE,
  INDEX `idx_book_id`(`book_id` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '学习计划表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for user_daily_statistics
-- ----------------------------
DROP TABLE IF EXISTS `user_daily_statistics`;
CREATE TABLE `user_daily_statistics`  (
  `stat_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '统计唯一ID',
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户ID',
  `stat_date` date NOT NULL COMMENT '统计日期',
  `new_learned_words` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '新学单词数',
  `tested_words` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '测试单词数',
  `correct_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '测试答对题数',
  `error_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '测试答错题数',
  `book_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '词书ID',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`stat_id`) USING BTREE,
  UNIQUE INDEX `uk_stat_id`(`stat_id` ASC) USING BTREE,
  INDEX `idx_user_id`(`user_id` ASC) USING BTREE,
  INDEX `idx_stat_date`(`stat_date` ASC) USING BTREE,
  INDEX `idx_book_id`(`book_id` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '用户每日统计表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for user_study_record
-- ----------------------------
DROP TABLE IF EXISTS `user_study_record`;
CREATE TABLE `user_study_record`  (
  `record_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '学习记录唯一ID',
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户ID',
  `plan_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '学习计划ID',
  `book_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '词书ID',
  `word_learn_count` int NOT NULL COMMENT '已学习单词数量',
  `study_date` date NOT NULL COMMENT '学习日期',
  `study_type` tinyint UNSIGNED NOT NULL DEFAULT 1 COMMENT '学习类型：1-新学 2-测试',
  `study_result` tinyint UNSIGNED NOT NULL DEFAULT 1 COMMENT '学习结果：1-认识 2-不认识',
  `is_mastered` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '是否掌握：0-否 1-是',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`record_id`) USING BTREE,
  UNIQUE INDEX `uk_record_id`(`record_id` ASC) USING BTREE,
  INDEX `idx_user_id`(`user_id` ASC) USING BTREE,
  INDEX `idx_plan_id`(`plan_id` ASC) USING BTREE,
  INDEX `idx_book_id`(`book_id` ASC) USING BTREE,
  INDEX `idx_word_id`(`word_learn_count` ASC) USING BTREE,
  INDEX `idx_study_date`(`study_date` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '用户学习记录表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for user_vocabulary_bank
-- ----------------------------
DROP TABLE IF EXISTS `user_vocabulary_bank`;
CREATE TABLE `user_vocabulary_bank`  (
  `bank_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '生词记录唯一ID',
  `user_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '用户ID',
  `book_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '词书ID',
  `word_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '单词ID',
  `add_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '加入生词库时间',
  `mastery_level` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '掌握程度：0-未掌握 1-已掌握',
  `error_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '测试答错次数',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`bank_id`) USING BTREE,
  UNIQUE INDEX `uk_bank_id`(`bank_id` ASC) USING BTREE,
  INDEX `idx_user_id`(`user_id` ASC) USING BTREE,
  INDEX `idx_word_id`(`word_id` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '生词库表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for vocabulary_book
-- ----------------------------
DROP TABLE IF EXISTS `vocabulary_book`;
CREATE TABLE `vocabulary_book`  (
  `book_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '词书唯一ID',
  `book_name` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '词书名称',
  `cover_image` varchar(500) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '封面图片',
  `word_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '词书单词总数量',
  `study_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '用户总学习次数',
  `status` tinyint UNSIGNED NOT NULL DEFAULT 1 COMMENT '状态：1-正常 2-禁用',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`book_id`) USING BTREE,
  UNIQUE INDEX `uk_book_id`(`book_id` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '词书表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Table structure for vocabulary_word
-- ----------------------------
DROP TABLE IF EXISTS `vocabulary_word`;
CREATE TABLE `vocabulary_word`  (
  `word_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '单词唯一ID',
  `book_id` varchar(22) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '词书ID',
  `english_word` varchar(20) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '英文单词',
  `phonetic_us` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '美式音标',
  `phonetic_uk` varchar(100) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '英式音标',
  `chinese_meaning` text CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL COMMENT '中文释义',
  `word_image` varchar(500) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '单词图片',
  `example_sentence` text CHARACTER SET utf8 COLLATE utf8_general_ci NULL COMMENT '例句',
  `example_translation` text CHARACTER SET utf8 COLLATE utf8_general_ci NULL COMMENT '例句翻译',
  `word_type` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '词性',
  `word_root` varchar(50) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '词根',
  `english_derivative` varchar(20) CHARACTER SET utf8 COLLATE utf8_general_ci NULL DEFAULT NULL COMMENT '派生词',
  `study_count` int UNSIGNED NOT NULL DEFAULT 0 COMMENT '学习次数',
  `is_deleted` tinyint UNSIGNED NOT NULL DEFAULT 0 COMMENT '删除标志：0-正常 1-已删除',
  `gmt_create` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gmt_modified` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`word_id`) USING BTREE,
  UNIQUE INDEX `uk_word_id`(`word_id` ASC) USING BTREE,
  INDEX `idx_english_word`(`english_word` ASC) USING BTREE,
  INDEX `idx_english_derivative`(`english_derivative` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_general_ci COMMENT = '词汇库' ROW_FORMAT = DYNAMIC;

SET FOREIGN_KEY_CHECKS = 1;
