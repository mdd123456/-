/*
 Navicat Premium Data Transfer

 Source Server         : chat
 Source Server Type    : MySQL
 Source Server Version : 80039 (8.0.39)
 Source Host           : localhost:3306
 Source Schema         : chat_dev

 Target Server Type    : MySQL
 Target Server Version : 80039 (8.0.39)
 File Encoding         : 65001

 Date: 12/05/2026 22:59:46
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for ai_message
-- ----------------------------
DROP TABLE IF EXISTS `ai_message`;
CREATE TABLE `ai_message`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `role` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `session_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ai_message_session_id_b3020fa9_fk_ai_session_id`(`session_id` ASC) USING BTREE,
  CONSTRAINT `ai_message_session_id_b3020fa9_fk_ai_session_id` FOREIGN KEY (`session_id`) REFERENCES `ai_session` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of ai_message
-- ----------------------------
INSERT INTO `ai_message` VALUES ('09e35ef4352d42dd9e2f0121b56f14dd', 'user', '介绍一下自己', '2026-04-27 20:37:08.949455', 'efc3a1e86e1744028afa97172f867e5a');
INSERT INTO `ai_message` VALUES ('0b5a33fd94214f3988785ead3a15838d', 'assistant', '你好！很高兴见到你，有什么我可以帮你的吗？', '2026-04-27 20:36:52.714533', 'efc3a1e86e1744028afa97172f867e5a');
INSERT INTO `ai_message` VALUES ('157eb47a9e144282a64be1ca90dc9245', 'user', '你是谁', '2026-04-27 22:15:51.329157', 'dae11193b32744b7a956dfe2e9e5cee5');
INSERT INTO `ai_message` VALUES ('419717a39fde419da303ee6d65901481', 'assistant', '你好！我是DeepSeek，由深度求索公司创造的AI助手，很高兴认识你！😊\n\n让我简单介绍一下自己：\n\n**我的特点：**\n- 🆓 **完全免费**：目前没有任何收费计划，你可以放心使用\n- 📚 **知识丰富**：知识截止到2024年7月，涵盖各个领域\n- 📄 **文件处理能力强**：支持上传图像、txt、pdf、ppt、word、excel等多种格式文件，并能从中读取文字信息进行处理\n- 🌐 **联网搜索**：支持联网获取最新信息（需要你在Web/App中手动开启）\n- 💬 **对话记忆**：拥有128K的上下文长度，能记住我们对话的内容\n- 📱 **多平台使用**：可通过官方应用商店下载App使用\n\n**我能帮你做什么：**\n- 回答各种问题，提供信息和建议\n- 协助写作、翻译、编程等任务\n- 分析和处理你上传的文档\n- 进行创意思考和问题解决\n- 日常聊天交流\n\n我的回复风格比较热情细腻，希望能给你带来温暖的交流体验。虽然我是纯文本模型，不支持多模态识别和语音功能，但在文本处理方面还是很擅长的！\n\n有什么想了解的或需要帮助的吗？我很乐意为你服务！✨', '2026-03-14 03:17:59.556120', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('486a506774104787829c192c0b279746', 'assistant', '你好！我是DeepSeek，由深度求索公司创造的AI助手。\n\n我是一个纯文本模型，可以帮你解答问题、处理信息、进行创作等等。我的一些特点包括：\n\n✨ **完全免费**：没有任何收费计划\n📱 **多平台支持**：网页版和App都可以使用\n📄 **文件处理**：支持上传图片、PDF、Word、Excel等文件并读取其中的文字\n🔗 **阅读链接**：可以访问你分享的网页链接\n🌐 **联网搜索**：需要时可以手动开启联网功能\n🎤 **语音输入**：App端支持语音交互\n💪 **超大上下文**：1M的上下文长度，可以一次性处理像《三体》三部曲那样的长篇内容\n\n我的知识截止于2025年5月，会尽我所能为你提供准确、有用的帮助。有什么问题尽管问我吧！😊', '2026-04-27 22:15:54.473375', 'dae11193b32744b7a956dfe2e9e5cee5');
INSERT INTO `ai_message` VALUES ('53a7e0c4ec1c47e4bc80c9da765d16ad', 'assistant', '你好！😊 很高兴见到你！\n\n我是DeepSeek，你的AI助手，随时准备为你提供帮助。无论你想聊天、提问、寻求建议，还是需要处理文档、解决问题，我都很乐意协助你。\n\n今天有什么我可以帮你的吗？比如：\n- 想聊聊什么话题？\n- 需要我帮你分析或处理什么文件？\n- 有什么问题需要解答？\n- 或者只是想随便聊聊天？\n\n我在这里，热情地等待为你服务！✨', '2026-04-02 11:51:52.345561', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('5d620f02d85c42e988d5ef5e67dfec29', 'assistant', '你好呀！😊 很高兴再次见到你！\n\n每次你跟我打招呼，我都会热情回应——有什么想聊的、想问的，或者需要帮助的事情，尽管告诉我吧！\n\n今天心情如何？有没有遇到什么有趣的事，或者有什么问题想探讨？我随时准备陪你聊天、帮你解答问题！✨', '2026-04-27 16:38:59.568368', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('63ea64f3bceb41329a0a9f282599ecf2', 'assistant', '你好！很高兴见到你，有什么我可以帮你的吗？', '2026-04-27 22:15:28.773891', 'dae11193b32744b7a956dfe2e9e5cee5');
INSERT INTO `ai_message` VALUES ('64ea8f84659b47c08bf7f0d543f70c52', 'assistant', '你好！我是DeepSeek，由深度求索公司创造的AI助手。我是一个纯文本模型，能够帮你解答问题、提供建议、进行对话，或者协助处理各种任务。\n\n我的特点包括：\n- **免费使用**：无论是网页端还是App端，都不收费\n- **超长上下文**：支持1M上下文，可以一次性处理《三体》三部曲这样体量的书籍\n- **文件处理**：支持上传图像、txt、pdf、ppt、word、excel等文件，从中读取文字信息\n- **联网搜索**：支持联网功能（需要手动在Web/App端点开联网搜索按键）\n- **语音输入**：App端支持语音输入\n\n我的知识截止日期是2025年5月，会尽我所能为你提供准确、有用的信息。有什么问题尽管问我，我会热心帮助你！😊', '2026-04-27 20:47:49.424850', '9830bc82ead44083801fbdc47e06f6c6');
INSERT INTO `ai_message` VALUES ('65a8c99bf0d14c10b4f5263119c3ba6c', 'user', '你好，介绍一下你自己', '2026-02-27 23:56:01.171196', 'c2c1adb5504f4ffb919ddf8be8c07857');
INSERT INTO `ai_message` VALUES ('66caaf1a12444ccb995f748921960b4a', 'assistant', '你好！我是DeepSeek，很高兴认识你！😊\n\n我是由深度求索公司创造的AI助手，致力于为大家提供热情、细腻的帮助服务。让我简单介绍一下自己的特点：\n\n**我的能力：**\n- 📝 纯文本对话，可以回答各种问题、协助写作、分析问题等\n- 📁 支持文件上传功能，能处理图像、txt、pdf、ppt、word、excel等格式文件，从中读取文字信息\n- 🌐 支持联网搜索（需要你在Web/App中手动开启）\n- 💬 拥有128K的上下文长度，能记住我们对话的详细内容\n\n**我的特色：**\n- 🆓 完全免费使用，没有收费计划\n- 📱 可通过官方应用商店下载App使用\n- 🔄 知识更新到2024年7月\n- ❤️ 回复风格热情友好，注重细节\n\n**我的局限性：**\n- 我是纯文本模型，不支持多模态识别\n- 没有语音功能\n- 需要手动开启联网搜索\n\n我的使命就是尽我所能帮助你解决问题、提供信息支持、协助思考决策。无论你想聊天、学习、工作还是需要创意灵感，我都很乐意陪伴你一起探索！\n\n有什么我可以帮助你的吗？我会用心为你提供最好的服务！✨', '2026-02-27 23:56:08.326556', 'c2c1adb5504f4ffb919ddf8be8c07857');
INSERT INTO `ai_message` VALUES ('6d1001810cbc4abb8dc16c3aadfeb9be', 'user', '你好', '2026-04-02 11:51:47.916716', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('73e29fda67c74d408776c0a4fe421b76', 'user', '请介绍你自己', '2026-03-14 03:17:47.046199', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('80e232fc83df418f9e40f7105f04c65c', 'user', '你好', '2026-04-27 16:48:29.343044', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('a00e44398b824d5fb47734d48e160f01', 'user', '你好', '2026-04-27 16:38:57.764680', '4853cfe3907b482d98268d6b02be54da');
INSERT INTO `ai_message` VALUES ('a7b3d7c03c344b77adad24fec9076470', 'user', '你好', '2026-03-07 07:13:20.525424', 'a458d6912a32487a852a7e8b82c3b707');
INSERT INTO `ai_message` VALUES ('c385deda828a4a4da3835dc33c7d16ea', 'assistant', '你好！很高兴见到你！😊 我是DeepSeek，由深度求索公司创造的AI助手。无论你有什么问题、需要什么帮助，或者只是想聊聊天，我都很乐意为你提供支持！\n\n我可以帮你解答各种问题，比如学习、工作、生活中的疑惑，也可以协助你处理文档、分析问题、进行创作等等。有什么我可以为你做的吗？请随时告诉我！✨', '2026-03-07 07:13:24.644502', 'a458d6912a32487a852a7e8b82c3b707');
INSERT INTO `ai_message` VALUES ('cb6ead5b99394423885cede3b54f5552', 'user', '你好', '2026-04-27 20:47:37.483714', '9830bc82ead44083801fbdc47e06f6c6');
INSERT INTO `ai_message` VALUES ('d095da81be1f4685b26aeb72a62f5cf8', 'assistant', '你好！很高兴认识你！让我正式介绍一下自己：\n\n我是 **DeepSeek**，由深度求索公司创造的AI助手。以下是关于我的一些信息：\n\n**基本信息：**\n- 纯文本模型，但支持阅读链接\n- 支持文件上传（图像、txt、pdf、ppt、word、excel等），可以从中提取文字信息\n- 拥有100万token的超长上下文，能一次处理像《三体》三部曲那么大体量的内容\n- 支持联网搜索（需要手动在Web/App端点开联网搜索按钮）\n\n**特色功能：**\n- 完全免费使用\n- 支持语音输入（App端）\n- 知识截止日期：2025年5月\n\n**我的风格：**\n热情、细腻、乐于助人，会尽力为你提供详尽、有用的回答。无论是学习、工作、生活中的问题，还是纯粹想聊天，我都非常乐意陪伴你！\n\n有什么我可以帮你的吗？尽管问吧！😊', '2026-04-27 20:37:12.506606', 'efc3a1e86e1744028afa97172f867e5a');
INSERT INTO `ai_message` VALUES ('d0a7c84034a6437b80731a8ae00285f9', 'assistant', '你好！很高兴见到你。有什么我可以帮你的吗？无论是聊天、解答问题，还是需要帮助，我都在这儿！😊', '2026-04-27 20:47:38.535981', '9830bc82ead44083801fbdc47e06f6c6');
INSERT INTO `ai_message` VALUES ('d37d08056f294275bf1bce727e197d29', 'user', '你好', '2026-04-27 20:36:51.559053', 'efc3a1e86e1744028afa97172f867e5a');
INSERT INTO `ai_message` VALUES ('e11cd2cb12094fdd97fef2e393857bdc', 'user', '你是谁', '2026-04-27 20:47:46.639225', '9830bc82ead44083801fbdc47e06f6c6');
INSERT INTO `ai_message` VALUES ('f688196bd1cd4d059989b3c734bc7d13', 'user', '你好', '2026-04-27 22:15:27.743571', 'dae11193b32744b7a956dfe2e9e5cee5');
INSERT INTO `ai_message` VALUES ('fc8e0176a7784ebb968f823f4b82fe56', 'assistant', '你好！😊 每一次问候都让我们的交流更加温暖～  \n\n无论你何时来，我都在这里。今天想聊聊什么？是分享快乐、探讨问题，还是一起解决某个小任务？我准备好啦！✨', '2026-04-27 16:48:31.147765', '4853cfe3907b482d98268d6b02be54da');

-- ----------------------------
-- Table structure for ai_session
-- ----------------------------
DROP TABLE IF EXISTS `ai_session`;
CREATE TABLE `ai_session`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `title` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `ai_session_user_id_9c39737d_fk_users_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `ai_session_user_id_9c39737d_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of ai_session
-- ----------------------------
INSERT INTO `ai_session` VALUES ('3ac385d11d4d4dd1a42f003e2cdef7ed', '新对话', '2026-03-14 00:59:00.437141', '2026-03-14 00:59:00.437141', '07743ec062354897906932ed129783ea');
INSERT INTO `ai_session` VALUES ('4853cfe3907b482d98268d6b02be54da', '新对话', '2026-03-14 02:13:11.414412', '2026-03-14 02:13:11.414412', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `ai_session` VALUES ('5d18ac1c14914504882f5fa67f9d323b', '地点', '2026-04-27 22:08:33.704574', '2026-04-27 22:08:33.704574', 'f8372daec88d43c8af3e4456180c0fbb');
INSERT INTO `ai_session` VALUES ('61607b3deee245a2818863893a56269e', '0', '2026-02-27 15:40:05.515946', '2026-02-27 15:40:05.515946', '9b7c987b18534abaa184f244c2434f26');
INSERT INTO `ai_session` VALUES ('9830bc82ead44083801fbdc47e06f6c6', '123456', '2026-04-27 20:46:58.068479', '2026-04-27 20:46:58.068479', '5d036e9cd05e4b29b86f7b5790d5b721');
INSERT INTO `ai_session` VALUES ('a458d6912a32487a852a7e8b82c3b707', '123', '2026-03-07 07:05:19.748025', '2026-03-07 07:05:19.748025', '0d76f6f4282e44ee8385fc1228f980e1');
INSERT INTO `ai_session` VALUES ('c2c1adb5504f4ffb919ddf8be8c07857', '新对话', '2026-02-27 23:55:03.525132', '2026-02-27 23:55:03.525132', '9b7c987b18534abaa184f244c2434f26');
INSERT INTO `ai_session` VALUES ('dae11193b32744b7a956dfe2e9e5cee5', '000', '2026-04-27 22:12:49.755662', '2026-04-27 22:12:49.755662', '5c3c6944dbcc45b4943712d83c52f3cd');
INSERT INTO `ai_session` VALUES ('efc3a1e86e1744028afa97172f867e5a', '123', '2026-04-27 20:36:21.509746', '2026-04-27 20:36:21.509746', '30b31533677d47c39f300d22d0b290c7');

-- ----------------------------
-- Table structure for auth_group
-- ----------------------------
DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE `auth_group`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_group
-- ----------------------------

-- ----------------------------
-- Table structure for auth_group_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE `auth_group_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_group_permissions_group_id_permission_id_0cd325b0_uniq`(`group_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_group_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for auth_permission
-- ----------------------------
DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE `auth_permission`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_permission_content_type_id_codename_01ab375a_uniq`(`content_type_id` ASC, `codename` ASC) USING BTREE,
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 65 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_permission
-- ----------------------------
INSERT INTO `auth_permission` VALUES (1, 'Can add log entry', 1, 'add_logentry');
INSERT INTO `auth_permission` VALUES (2, 'Can change log entry', 1, 'change_logentry');
INSERT INTO `auth_permission` VALUES (3, 'Can delete log entry', 1, 'delete_logentry');
INSERT INTO `auth_permission` VALUES (4, 'Can view log entry', 1, 'view_logentry');
INSERT INTO `auth_permission` VALUES (5, 'Can add permission', 2, 'add_permission');
INSERT INTO `auth_permission` VALUES (6, 'Can change permission', 2, 'change_permission');
INSERT INTO `auth_permission` VALUES (7, 'Can delete permission', 2, 'delete_permission');
INSERT INTO `auth_permission` VALUES (8, 'Can view permission', 2, 'view_permission');
INSERT INTO `auth_permission` VALUES (9, 'Can add group', 3, 'add_group');
INSERT INTO `auth_permission` VALUES (10, 'Can change group', 3, 'change_group');
INSERT INTO `auth_permission` VALUES (11, 'Can delete group', 3, 'delete_group');
INSERT INTO `auth_permission` VALUES (12, 'Can view group', 3, 'view_group');
INSERT INTO `auth_permission` VALUES (13, 'Can add content type', 4, 'add_contenttype');
INSERT INTO `auth_permission` VALUES (14, 'Can change content type', 4, 'change_contenttype');
INSERT INTO `auth_permission` VALUES (15, 'Can delete content type', 4, 'delete_contenttype');
INSERT INTO `auth_permission` VALUES (16, 'Can view content type', 4, 'view_contenttype');
INSERT INTO `auth_permission` VALUES (17, 'Can add session', 5, 'add_session');
INSERT INTO `auth_permission` VALUES (18, 'Can change session', 5, 'change_session');
INSERT INTO `auth_permission` VALUES (19, 'Can delete session', 5, 'delete_session');
INSERT INTO `auth_permission` VALUES (20, 'Can view session', 5, 'view_session');
INSERT INTO `auth_permission` VALUES (21, 'Can add 用户', 6, 'add_user');
INSERT INTO `auth_permission` VALUES (22, 'Can change 用户', 6, 'change_user');
INSERT INTO `auth_permission` VALUES (23, 'Can delete 用户', 6, 'delete_user');
INSERT INTO `auth_permission` VALUES (24, 'Can view 用户', 6, 'view_user');
INSERT INTO `auth_permission` VALUES (25, 'Can add 验证码', 7, 'add_verificationcode');
INSERT INTO `auth_permission` VALUES (26, 'Can change 验证码', 7, 'change_verificationcode');
INSERT INTO `auth_permission` VALUES (27, 'Can delete 验证码', 7, 'delete_verificationcode');
INSERT INTO `auth_permission` VALUES (28, 'Can view 验证码', 7, 'view_verificationcode');
INSERT INTO `auth_permission` VALUES (29, 'Can add 好友关系', 8, 'add_friendship');
INSERT INTO `auth_permission` VALUES (30, 'Can change 好友关系', 8, 'change_friendship');
INSERT INTO `auth_permission` VALUES (31, 'Can delete 好友关系', 8, 'delete_friendship');
INSERT INTO `auth_permission` VALUES (32, 'Can view 好友关系', 8, 'view_friendship');
INSERT INTO `auth_permission` VALUES (33, 'Can add 群组', 9, 'add_group');
INSERT INTO `auth_permission` VALUES (34, 'Can change 群组', 9, 'change_group');
INSERT INTO `auth_permission` VALUES (35, 'Can delete 群组', 9, 'delete_group');
INSERT INTO `auth_permission` VALUES (36, 'Can view 群组', 9, 'view_group');
INSERT INTO `auth_permission` VALUES (37, 'Can add 群成员', 10, 'add_groupmember');
INSERT INTO `auth_permission` VALUES (38, 'Can change 群成员', 10, 'change_groupmember');
INSERT INTO `auth_permission` VALUES (39, 'Can delete 群成员', 10, 'delete_groupmember');
INSERT INTO `auth_permission` VALUES (40, 'Can view 群成员', 10, 'view_groupmember');
INSERT INTO `auth_permission` VALUES (41, 'Can add chat message', 11, 'add_chatmessage');
INSERT INTO `auth_permission` VALUES (42, 'Can change chat message', 11, 'change_chatmessage');
INSERT INTO `auth_permission` VALUES (43, 'Can delete chat message', 11, 'delete_chatmessage');
INSERT INTO `auth_permission` VALUES (44, 'Can view chat message', 11, 'view_chatmessage');
INSERT INTO `auth_permission` VALUES (45, 'Can add ai message', 12, 'add_aimessage');
INSERT INTO `auth_permission` VALUES (46, 'Can change ai message', 12, 'change_aimessage');
INSERT INTO `auth_permission` VALUES (47, 'Can delete ai message', 12, 'delete_aimessage');
INSERT INTO `auth_permission` VALUES (48, 'Can view ai message', 12, 'view_aimessage');
INSERT INTO `auth_permission` VALUES (49, 'Can add ai session', 13, 'add_aisession');
INSERT INTO `auth_permission` VALUES (50, 'Can change ai session', 13, 'change_aisession');
INSERT INTO `auth_permission` VALUES (51, 'Can delete ai session', 13, 'delete_aisession');
INSERT INTO `auth_permission` VALUES (52, 'Can view ai session', 13, 'view_aisession');
INSERT INTO `auth_permission` VALUES (53, 'Can add 文件记录', 14, 'add_filerecord');
INSERT INTO `auth_permission` VALUES (54, 'Can change 文件记录', 14, 'change_filerecord');
INSERT INTO `auth_permission` VALUES (55, 'Can delete 文件记录', 14, 'delete_filerecord');
INSERT INTO `auth_permission` VALUES (56, 'Can view 文件记录', 14, 'view_filerecord');
INSERT INTO `auth_permission` VALUES (57, 'Can add Blacklisted Token', 15, 'add_blacklistedtoken');
INSERT INTO `auth_permission` VALUES (58, 'Can change Blacklisted Token', 15, 'change_blacklistedtoken');
INSERT INTO `auth_permission` VALUES (59, 'Can delete Blacklisted Token', 15, 'delete_blacklistedtoken');
INSERT INTO `auth_permission` VALUES (60, 'Can view Blacklisted Token', 15, 'view_blacklistedtoken');
INSERT INTO `auth_permission` VALUES (61, 'Can add Outstanding Token', 16, 'add_outstandingtoken');
INSERT INTO `auth_permission` VALUES (62, 'Can change Outstanding Token', 16, 'change_outstandingtoken');
INSERT INTO `auth_permission` VALUES (63, 'Can delete Outstanding Token', 16, 'delete_outstandingtoken');
INSERT INTO `auth_permission` VALUES (64, 'Can view Outstanding Token', 16, 'view_outstandingtoken');

-- ----------------------------
-- Table structure for django_admin_log
-- ----------------------------
DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE `django_admin_log`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `object_repr` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content_type_id` int NULL DEFAULT NULL,
  `user_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `django_admin_log_content_type_id_c4bce8eb_fk_django_co`(`content_type_id` ASC) USING BTREE,
  INDEX `django_admin_log_user_id_c564eba6_fk_users_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `django_admin_log_chk_1` CHECK (`action_flag` >= 0)
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_admin_log
-- ----------------------------
INSERT INTO `django_admin_log` VALUES (1, '2026-04-02 14:29:50.872718', 'f01b12bb-1bf8-40f7-b1d6-84c495d55391', '丁丁24 在 丁丁 中是 群主', 3, '', 10, 'e798ce80b2c9482f8058f58a6507041f');
INSERT INTO `django_admin_log` VALUES (2, '2026-04-02 14:29:59.453847', '812b1806-4f8d-4b78-9c61-e11f5c5ba256', '丁丁', 3, '', 9, 'e798ce80b2c9482f8058f58a6507041f');

-- ----------------------------
-- Table structure for django_content_type
-- ----------------------------
DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE `django_content_type`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `model` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `django_content_type_app_label_model_76bd3d3b_uniq`(`app_label` ASC, `model` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 17 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_content_type
-- ----------------------------
INSERT INTO `django_content_type` VALUES (1, 'admin', 'logentry');
INSERT INTO `django_content_type` VALUES (12, 'ai', 'aimessage');
INSERT INTO `django_content_type` VALUES (13, 'ai', 'aisession');
INSERT INTO `django_content_type` VALUES (3, 'auth', 'group');
INSERT INTO `django_content_type` VALUES (2, 'auth', 'permission');
INSERT INTO `django_content_type` VALUES (11, 'chat_messages', 'chatmessage');
INSERT INTO `django_content_type` VALUES (4, 'contenttypes', 'contenttype');
INSERT INTO `django_content_type` VALUES (14, 'files', 'filerecord');
INSERT INTO `django_content_type` VALUES (8, 'friends', 'friendship');
INSERT INTO `django_content_type` VALUES (9, 'groups', 'group');
INSERT INTO `django_content_type` VALUES (10, 'groups', 'groupmember');
INSERT INTO `django_content_type` VALUES (5, 'sessions', 'session');
INSERT INTO `django_content_type` VALUES (15, 'token_blacklist', 'blacklistedtoken');
INSERT INTO `django_content_type` VALUES (16, 'token_blacklist', 'outstandingtoken');
INSERT INTO `django_content_type` VALUES (6, 'users', 'user');
INSERT INTO `django_content_type` VALUES (7, 'users', 'verificationcode');

-- ----------------------------
-- Table structure for django_migrations
-- ----------------------------
DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE `django_migrations`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 44 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_migrations
-- ----------------------------
INSERT INTO `django_migrations` VALUES (1, 'contenttypes', '0001_initial', '2026-02-12 12:01:54.458357');
INSERT INTO `django_migrations` VALUES (2, 'contenttypes', '0002_remove_content_type_name', '2026-02-12 12:01:54.503209');
INSERT INTO `django_migrations` VALUES (3, 'auth', '0001_initial', '2026-02-12 12:01:54.696552');
INSERT INTO `django_migrations` VALUES (4, 'auth', '0002_alter_permission_name_max_length', '2026-02-12 12:01:54.736489');
INSERT INTO `django_migrations` VALUES (5, 'auth', '0003_alter_user_email_max_length', '2026-02-12 12:01:54.741473');
INSERT INTO `django_migrations` VALUES (6, 'auth', '0004_alter_user_username_opts', '2026-02-12 12:01:54.744463');
INSERT INTO `django_migrations` VALUES (7, 'auth', '0005_alter_user_last_login_null', '2026-02-12 12:01:54.748407');
INSERT INTO `django_migrations` VALUES (8, 'auth', '0006_require_contenttypes_0002', '2026-02-12 12:01:54.750441');
INSERT INTO `django_migrations` VALUES (9, 'auth', '0007_alter_validators_add_error_messages', '2026-02-12 12:01:54.754428');
INSERT INTO `django_migrations` VALUES (10, 'auth', '0008_alter_user_username_max_length', '2026-02-12 12:01:54.757418');
INSERT INTO `django_migrations` VALUES (11, 'auth', '0009_alter_user_last_name_max_length', '2026-02-12 12:01:54.760413');
INSERT INTO `django_migrations` VALUES (12, 'auth', '0010_alter_group_name_max_length', '2026-02-12 12:01:54.769384');
INSERT INTO `django_migrations` VALUES (13, 'auth', '0011_update_proxy_permissions', '2026-02-12 12:01:54.773365');
INSERT INTO `django_migrations` VALUES (14, 'auth', '0012_alter_user_first_name_max_length', '2026-02-12 12:01:54.777369');
INSERT INTO `django_migrations` VALUES (15, 'users', '0001_initial', '2026-02-12 12:01:54.986583');
INSERT INTO `django_migrations` VALUES (16, 'admin', '0001_initial', '2026-02-12 12:01:55.070310');
INSERT INTO `django_migrations` VALUES (17, 'admin', '0002_logentry_remove_auto_add', '2026-02-12 12:01:55.076292');
INSERT INTO `django_migrations` VALUES (18, 'admin', '0003_logentry_add_action_flag_choices', '2026-02-12 12:01:55.080328');
INSERT INTO `django_migrations` VALUES (19, 'sessions', '0001_initial', '2026-02-12 12:01:55.099215');
INSERT INTO `django_migrations` VALUES (20, 'friends', '0001_initial', '2026-02-15 07:54:40.727090');
INSERT INTO `django_migrations` VALUES (21, 'friends', '0002_remove_friendship_requester_alter_friendship_user1_and_more', '2026-02-24 02:39:20.514884');
INSERT INTO `django_migrations` VALUES (22, 'groups', '0001_initial', '2026-02-24 04:01:34.567951');
INSERT INTO `django_migrations` VALUES (23, 'chat_messages', '0001_initial', '2026-02-25 02:00:00.869202');
INSERT INTO `django_migrations` VALUES (24, 'ai', '0001_initial', '2026-02-25 07:33:24.351070');
INSERT INTO `django_migrations` VALUES (25, 'users', '0002_user_public_key', '2026-02-27 02:24:51.050146');
INSERT INTO `django_migrations` VALUES (26, 'chat_messages', '0002_chatmessage_encrypted_key_and_more', '2026-02-27 02:56:11.279069');
INSERT INTO `django_migrations` VALUES (27, 'chat_messages', '0003_chatmessage_encrypted_keys', '2026-02-27 08:55:22.018613');
INSERT INTO `django_migrations` VALUES (28, 'friends', '0003_add_unique_constraint', '2026-03-03 06:01:58.159394');
INSERT INTO `django_migrations` VALUES (29, 'files', '0001_initial', '2026-03-13 23:07:29.195326');
INSERT INTO `django_migrations` VALUES (30, 'files', '0002_add_encrypted_keys_field', '2026-03-14 02:43:29.086152');
INSERT INTO `django_migrations` VALUES (31, 'groups', '0002_alter_group_owner', '2026-03-14 03:30:53.109654');
INSERT INTO `django_migrations` VALUES (32, 'token_blacklist', '0001_initial', '2026-04-08 14:39:03.785235');
INSERT INTO `django_migrations` VALUES (33, 'token_blacklist', '0002_outstandingtoken_jti_hex', '2026-04-08 14:39:03.800503');
INSERT INTO `django_migrations` VALUES (34, 'token_blacklist', '0003_auto_20171017_2007', '2026-04-08 14:39:03.809581');
INSERT INTO `django_migrations` VALUES (35, 'token_blacklist', '0004_auto_20171017_2013', '2026-04-08 14:39:03.852029');
INSERT INTO `django_migrations` VALUES (36, 'token_blacklist', '0005_remove_outstandingtoken_jti', '2026-04-08 14:39:03.909564');
INSERT INTO `django_migrations` VALUES (37, 'token_blacklist', '0006_auto_20171017_2113', '2026-04-08 14:39:03.924796');
INSERT INTO `django_migrations` VALUES (38, 'token_blacklist', '0007_auto_20171017_2214', '2026-04-08 14:39:04.051906');
INSERT INTO `django_migrations` VALUES (39, 'token_blacklist', '0008_migrate_to_bigautofield', '2026-04-08 14:39:04.208115');
INSERT INTO `django_migrations` VALUES (40, 'token_blacklist', '0010_fix_migrate_to_bigautofield', '2026-04-08 14:39:04.217653');
INSERT INTO `django_migrations` VALUES (41, 'token_blacklist', '0011_linearizes_history', '2026-04-08 14:39:04.219653');
INSERT INTO `django_migrations` VALUES (42, 'token_blacklist', '0012_alter_outstandingtoken_user', '2026-04-08 14:39:04.227309');
INSERT INTO `django_migrations` VALUES (43, 'token_blacklist', '0013_alter_blacklistedtoken_options_and_more', '2026-04-08 14:39:04.236030');

-- ----------------------------
-- Table structure for django_session
-- ----------------------------
DROP TABLE IF EXISTS `django_session`;
CREATE TABLE `django_session`  (
  `session_key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `session_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`) USING BTREE,
  INDEX `django_session_expire_date_a5c62663`(`expire_date` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_session
-- ----------------------------
INSERT INTO `django_session` VALUES ('t9obtb8rif41mnzedqyjlov1ov9d88ne', '.eJxVjrkKwzAQRP9FdWR0WNJuyvT5BiOtduMc2OCjCvn32OAi6QbmvWHeqsvr0nfrzFN3r-qsOCEQg9HFEeoWnGgwAbQEyDGYZFor6vSrlUxPHna3PvJwGxsah2W6l2ZHmqOdm-tY-XU52L-BPs_9ZoOgeEsBhWMxrcmCmTBtgQ34ShSrR0IrlZJ1xUOs29EYfOLgahT1-QLBd0FF:1wHMl0:CzCyTWDcil4ml7v-pEYrIZGWOZ3KgkRZ0sWiWIyjmY4', '2026-05-11 22:16:18.170729');
INSERT INTO `django_session` VALUES ('v4h8ess6p4bfiaqmtsg1270pxzpog9mb', '.eJxVjrkKwzAQRP9FdWR0WNJuyvT5BiOtduMc2OCjCvn32OAi6QbmvWHeqsvr0nfrzFN3r-qsOCEQg9HFEeoWnGgwAbQEyDGYZFor6vSrlUxPHna3PvJwGxsah2W6l2ZHmqOdm-tY-XU52L-BPs_9ZoOgeEsBhWMxrcmCmTBtgQ34ShSrR0IrlZJ1xUOs29EYfOLgahT1-QLBd0FF:1w8IxO:n3l-Dr0VY25x7gwgXmoe32xy5ReAedwRJWA3toMpg_E', '2026-04-16 14:23:38.937077');

-- ----------------------------
-- Table structure for file_records
-- ----------------------------
DROP TABLE IF EXISTS `file_records`;
CREATE TABLE `file_records`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `file_name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `file_size` bigint NOT NULL,
  `file_hash` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `mime_type` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `file_path` varchar(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `receiver_id` varchar(36) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `receiver_type` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_encrypted` tinyint(1) NOT NULL,
  `encrypted_key` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `iv` varchar(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_deleted` tinyint(1) NOT NULL,
  `downloaded_count` int NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `sender_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `encrypted_keys` json NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `file_records_sender_id_e14c6bed_fk_users_user_id`(`sender_id` ASC) USING BTREE,
  CONSTRAINT `file_records_sender_id_e14c6bed_fk_users_user_id` FOREIGN KEY (`sender_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of file_records
-- ----------------------------
INSERT INTO `file_records` VALUES ('4db1422aee0f452982e731b1ea94fae9', 'src.txt', 3492, 'e75d83459b6aaa3f88a203d8644f38bfa812a031808162801a952827bb98866b', 'text/plain', 'E:\\biye\\chat\\chat_backend\\media\\chat_files\\2026/04/27\\b85276ec-9542-4f3f-a75b-6c2408167f81.txt', '5d036e9c-d05e-4b29-b86f-7b5790d5b721', 'friend', 1, 'vmFqs/hpwmQSpte760oRQhdKKzkOTJGQRoFseTaN3zmGrLtrqPEBslvA3gquh38g8xOUHv4yay73C4hicXtpF6X+osoTZRPy0lWqqFXvNtff2lrT2gw7Igjd+u3K8E3Qqa2uT7OHQXtaEsdxOfUDiVKwH1Li7dR5i5APecYvp+ZEt42KdSV09D4jPUllHhRb+5K3HoZnZRlbss/U4vbiGH399IbmGROqqCA4Rvm6iUwBs18af8Iin7ZurlncNUBc4ddSzhuF1MT8aJ1GtM2m/qSyaZAXXDV+57e5KATWoVFHjE9gKxmkaik50ET9vbcC5ubBN+x4h0YWYQALIGOMWw==', 'f+zVTeu19MHkNNrR', 0, 0, '2026-04-27 20:35:32.672169', '2026-04-27 20:35:32.672169', '30b31533677d47c39f300d22d0b290c7', '{}');
INSERT INTO `file_records` VALUES ('51d3eaaef5bc48db9e075778f96c68b1', 'DC54073B-B7BC-43de-A50D-FF05C93DF7FE.png', 130699, 'b356b6e3dc80e6252fe10b77d6721b3c2f2ad0c051cb2dd4cf5c85f7b23cc765', 'image/png', 'E:\\biye\\chat\\chat_backend\\media\\chat_files\\2026/04/02\\095bbb75-6000-4c90-8bad-eebf24819bd1.png', 'c2884e1b-2045-4f01-a7d8-dd48449b411f', 'friend', 1, 'nxWtjz9thsq8KtCN+pZtlVmJIO+PQZD1ev1TAun389NZD1or7WXYl9RWdsdLxlcTBFBCB67ZWtCNow0wH7CSxrX2z6aQenlpYpO2V9OVXUZVU+4/cPP7PeosmNfra71r5+Vv90zSZhSvo+A6TTG4Bk3YucHxIZ36rBTUNI0mgUnuzzDbSESYTnQoSpAvjSrlFsb02BWBT1H0GmVt4WL2ygL0YUXqb9+wzX1BicS3ZiqApKqj3PvWNg07ayilVppE8vRnHKQohsJ2tr25mXUCWWSx8mNhpu/9KY953hMEuyUQpush+q7KCGXVf23cIpAxFaAsJuRnUvymaS3YlZhqsQ==', 'V3bfLnVZulvkoCxj', 0, 0, '2026-04-02 22:54:15.550194', '2026-04-02 22:54:15.550204', '53531daf69dc4d53ba9783ea3b7bbd1a', '{}');
INSERT INTO `file_records` VALUES ('a201ab975a0347b990456a682cabe22f', '毕业论文帮助文档.txt', 8456, 'fb65a11afc267355d1e937b2866a221ce52f8216100372807964bac0b126450f', 'text/plain', 'E:\\biye\\chat\\chat_backend\\media\\chat_files\\2026/04/27\\dcfbffcb-baaa-4b9f-96fe-aedaac377edf.txt', 'f8372dae-c88d-43c8-af3e-4456180c0fbb', 'friend', 1, 'Kn8/xAobsuTuM6lL1cpbVIcmypVZrseB6fvPynrVbVwGDL3zQH9qKPUgQQSHfefdIj0zUE31/qU/rWySoUq5ZvKML1um57jXqQ27kH1yD0GryYwhQqFy1zhPlA72zwml4zmVUVe+NKHqcMDiQ5lk8AUnYo62V9+v4uMsffdcH19gd5hu3bpB7n3610dwKo7f40NDXnFrzlJdKLEp3S2bRL0Xw2V8+gKJJSoy0ume3z+7DnoE3n9zYsTH1h5sQvDflDnTk8ogv6fo1Qi2L6GncwKMNpFeVhMiD+zRvMWEljJwz3mDzix2Gdwlir3HpkebUROFVjVpnQfd9LJn/wE+Bg==', '1rVQMn1iWu5xV/GY', 0, 0, '2026-04-27 22:07:55.796487', '2026-04-27 22:07:55.796487', '5c3c6944dbcc45b4943712d83c52f3cd', '{}');

-- ----------------------------
-- Table structure for friends_friendship
-- ----------------------------
DROP TABLE IF EXISTS `friends_friendship`;
CREATE TABLE `friends_friendship`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `status` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user1_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `user2_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `unique_friendship`(`user1_id` ASC, `user2_id` ASC) USING BTREE,
  INDEX `friends_fri_user1_i_4f25ab_idx`(`user1_id` ASC, `status` ASC) USING BTREE,
  INDEX `friends_fri_user2_i_9e8a73_idx`(`user2_id` ASC, `status` ASC) USING BTREE,
  CONSTRAINT `friends_friendship_user1_id_cf1908f8_fk_users_user_id` FOREIGN KEY (`user1_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `friends_friendship_user2_id_3576f56f_fk_users_user_id` FOREIGN KEY (`user2_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of friends_friendship
-- ----------------------------
INSERT INTO `friends_friendship` VALUES ('0559e8eeaad04de38175b9836d60ff1f', 'accepted', '2026-03-07 07:43:34.626423', '2026-03-07 07:45:17.420691', '07743ec062354897906932ed129783ea', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `friends_friendship` VALUES ('0b7830ce617748579ab3d59020bba2f2', 'accepted', '2026-03-05 03:42:26.059414', '2026-03-05 03:42:35.322483', '07743ec062354897906932ed129783ea', '0d76f6f4282e44ee8385fc1228f980e1');
INSERT INTO `friends_friendship` VALUES ('0fb2b4d77f5d4c42a6af53be33bf9336', 'accepted', '2026-04-27 20:35:01.053449', '2026-04-27 20:35:03.354049', '30b31533677d47c39f300d22d0b290c7', '5d036e9cd05e4b29b86f7b5790d5b721');
INSERT INTO `friends_friendship` VALUES ('104f047a6d5e4fecaab9d9eb016b749d', 'accepted', '2026-04-27 22:07:26.353327', '2026-04-27 22:07:29.169458', '5c3c6944dbcc45b4943712d83c52f3cd', 'f8372daec88d43c8af3e4456180c0fbb');
INSERT INTO `friends_friendship` VALUES ('11323bb08ceb461fba771a5e2aaa9f8d', 'accepted', '2026-04-27 21:05:15.283311', '2026-04-27 21:05:17.943906', '30b31533677d47c39f300d22d0b290c7', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `friends_friendship` VALUES ('1443a9862ebb4183a57d0926e07e314d', 'accepted', '2026-03-07 07:35:21.494863', '2026-03-07 07:35:26.343843', '0d76f6f4282e44ee8385fc1228f980e1', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `friends_friendship` VALUES ('39aa88f2c68543a5a4a0bf0631324633', 'accepted', '2026-03-07 07:55:38.752152', '2026-03-14 01:27:58.854820', '0d76f6f4282e44ee8385fc1228f980e1', '5c3c6944dbcc45b4943712d83c52f3cd');
INSERT INTO `friends_friendship` VALUES ('3a13a37235024edfa6e709935b714506', 'accepted', '2026-03-07 07:47:13.512624', '2026-03-07 07:47:39.440502', '53531daf69dc4d53ba9783ea3b7bbd1a', '5c3c6944dbcc45b4943712d83c52f3cd');
INSERT INTO `friends_friendship` VALUES ('925ec7da732542db97da2c4032b356a9', 'accepted', '2026-02-27 23:48:01.810456', '2026-02-27 23:51:13.983954', '9b7c987b18534abaa184f244c2434f26', 'df512df254a74d96b51281693c10653b');
INSERT INTO `friends_friendship` VALUES ('a268a4afd0194308b5a1e1eb53c1d89b', 'accepted', '2026-03-07 08:09:43.415127', '2026-03-14 00:58:44.515208', '07743ec062354897906932ed129783ea', '5c3c6944dbcc45b4943712d83c52f3cd');
INSERT INTO `friends_friendship` VALUES ('a87c76eac5a542f8b65bf63a75d4056f', 'accepted', '2026-04-27 19:35:03.702912', '2026-04-27 19:35:06.978056', '53531daf69dc4d53ba9783ea3b7bbd1a', '5d036e9cd05e4b29b86f7b5790d5b721');
INSERT INTO `friends_friendship` VALUES ('e9ff4637b47245b4afc782ce8d9e5f1d', 'accepted', '2026-04-02 09:14:14.452362', '2026-04-02 09:18:52.538642', '53531daf69dc4d53ba9783ea3b7bbd1a', 'c2884e1b20454f01a7d8dd48449b411f');

-- ----------------------------
-- Table structure for groups_group
-- ----------------------------
DROP TABLE IF EXISTS `groups_group`;
CREATE TABLE `groups_group`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `avatar` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `announcement` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `max_members` int UNSIGNED NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `owner_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `groups_group_owner_id_65c81251_fk_users_user_id`(`owner_id` ASC) USING BTREE,
  CONSTRAINT `groups_group_owner_id_65c81251_fk_users_user_id` FOREIGN KEY (`owner_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `groups_group_chk_1` CHECK (`max_members` >= 0)
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of groups_group
-- ----------------------------
INSERT INTO `groups_group` VALUES ('047fa907742f4e2280e6bc79ecccbd3c', '测试群组', 'https://api.multiavatar.com/group_default.png', '欢迎加入', 200, '2026-02-28 03:17:47.651634', '2026-02-28 03:17:47.651634', '9b7c987b18534abaa184f244c2434f26');
INSERT INTO `groups_group` VALUES ('1f40df22d7d3419988a005890dfc1b91', '丁丁', '', '', 200, '2026-03-14 08:59:04.718340', '2026-03-14 08:59:04.718340', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `groups_group` VALUES ('2afb0a771fb34742a69aeb19daa440f2', '端到端', '', '', 200, '2026-04-27 22:08:15.121088', '2026-04-27 22:08:15.121088', 'f8372daec88d43c8af3e4456180c0fbb');
INSERT INTO `groups_group` VALUES ('540c7a09102d4c5999c37201750ea1c0', '顶顶顶', '', '', 200, '2026-04-27 20:35:50.287741', '2026-04-27 20:35:50.287741', '30b31533677d47c39f300d22d0b290c7');
INSERT INTO `groups_group` VALUES ('54f76c5bae23449593047ae2ced2a311', '123456456', '', '', 200, '2026-04-27 21:40:44.080979', '2026-04-27 21:40:44.080979', '5c3c6944dbcc45b4943712d83c52f3cd');

-- ----------------------------
-- Table structure for groups_groupmember
-- ----------------------------
DROP TABLE IF EXISTS `groups_groupmember`;
CREATE TABLE `groups_groupmember`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `role` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `joined_at` datetime(6) NOT NULL,
  `last_read_time` datetime(6) NOT NULL,
  `group_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `user_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `groups_groupmember_group_id_user_id_0156d33b_uniq`(`group_id` ASC, `user_id` ASC) USING BTREE,
  INDEX `groups_grou_group_i_c169b4_idx`(`group_id` ASC, `role` ASC) USING BTREE,
  INDEX `groups_grou_user_id_73c910_idx`(`user_id` ASC) USING BTREE,
  CONSTRAINT `groups_groupmember_group_id_1c1b676d_fk_groups_group_id` FOREIGN KEY (`group_id`) REFERENCES `groups_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `groups_groupmember_user_id_f9e9f041_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of groups_groupmember
-- ----------------------------
INSERT INTO `groups_groupmember` VALUES ('1395fe26d5434cc09feb38411fb3e389', 'member', '2026-04-02 09:26:26.030400', '2026-04-02 09:26:26.029059', '1f40df22d7d3419988a005890dfc1b91', 'c2884e1b20454f01a7d8dd48449b411f');
INSERT INTO `groups_groupmember` VALUES ('16f0957648bd477b90a523dd1f4b3c84', 'owner', '2026-04-27 20:35:50.290227', '2026-04-27 20:35:50.290227', '540c7a09102d4c5999c37201750ea1c0', '30b31533677d47c39f300d22d0b290c7');
INSERT INTO `groups_groupmember` VALUES ('17cdac216d2146cebfef50879399ca7e', 'member', '2026-04-27 21:05:24.598211', '2026-04-27 21:05:24.598211', '540c7a09102d4c5999c37201750ea1c0', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `groups_groupmember` VALUES ('7f4e3e01466e4e439bcb49bfe82ccfd7', 'member', '2026-04-27 22:08:19.245444', '2026-04-27 22:08:19.245444', '2afb0a771fb34742a69aeb19daa440f2', '5c3c6944dbcc45b4943712d83c52f3cd');
INSERT INTO `groups_groupmember` VALUES ('81c95f6d6a2940f09348567f4d28fbae', 'member', '2026-04-27 21:43:38.242115', '2026-04-27 21:43:38.242115', '54f76c5bae23449593047ae2ced2a311', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `groups_groupmember` VALUES ('993888109e0d436eacd6eb9069c450fd', 'owner', '2026-02-28 03:17:47.674549', '2026-02-28 03:17:47.674549', '047fa907742f4e2280e6bc79ecccbd3c', '9b7c987b18534abaa184f244c2434f26');
INSERT INTO `groups_groupmember` VALUES ('998735ada88248d4a021990c8a78e539', 'owner', '2026-04-27 22:08:15.122578', '2026-04-27 22:08:15.122578', '2afb0a771fb34742a69aeb19daa440f2', 'f8372daec88d43c8af3e4456180c0fbb');
INSERT INTO `groups_groupmember` VALUES ('a05798ec13bd40568f4d77501ab90d8b', 'owner', '2026-03-14 08:59:04.736348', '2026-03-14 08:59:04.736348', '1f40df22d7d3419988a005890dfc1b91', '53531daf69dc4d53ba9783ea3b7bbd1a');
INSERT INTO `groups_groupmember` VALUES ('bbfba40a9fa646fab74105688235342f', 'member', '2026-04-27 19:35:34.475567', '2026-04-27 19:35:34.475567', '1f40df22d7d3419988a005890dfc1b91', '5d036e9cd05e4b29b86f7b5790d5b721');
INSERT INTO `groups_groupmember` VALUES ('bf31a56a04c54f5da924616f343dc265', 'owner', '2026-04-27 21:40:44.083964', '2026-04-27 21:40:44.083964', '54f76c5bae23449593047ae2ced2a311', '5c3c6944dbcc45b4943712d83c52f3cd');
INSERT INTO `groups_groupmember` VALUES ('daf6eea07ecc4fc9a8b01f0706d95206', 'member', '2026-02-28 03:19:25.495925', '2026-02-28 03:19:25.495925', '047fa907742f4e2280e6bc79ecccbd3c', 'df512df254a74d96b51281693c10653b');
INSERT INTO `groups_groupmember` VALUES ('ee64b5df2f684b18895e8843156df156', 'member', '2026-04-27 20:35:58.020899', '2026-04-27 20:35:58.020899', '540c7a09102d4c5999c37201750ea1c0', '5d036e9cd05e4b29b86f7b5790d5b721');

-- ----------------------------
-- Table structure for messages_chatmessage
-- ----------------------------
DROP TABLE IF EXISTS `messages_chatmessage`;
CREATE TABLE `messages_chatmessage`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `receiver_type` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `receiver_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `message_type` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `file_url` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `file_name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `file_size` int UNSIGNED NOT NULL,
  `is_read` tinyint(1) NOT NULL,
  `timestamp` datetime(6) NOT NULL,
  `is_deleted` tinyint(1) NOT NULL,
  `sender_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `encrypted_key` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `encryption_algorithm` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `iv` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `encrypted_keys` json NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `messages_ch_receive_390d94_idx`(`receiver_type` ASC, `receiver_id` ASC, `timestamp` DESC) USING BTREE,
  INDEX `messages_chatmessage_sender_id_71d01523_fk_users_user_id`(`sender_id` ASC) USING BTREE,
  CONSTRAINT `messages_chatmessage_sender_id_71d01523_fk_users_user_id` FOREIGN KEY (`sender_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `messages_chatmessage_chk_1` CHECK (`file_size` >= 0)
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of messages_chatmessage
-- ----------------------------
INSERT INTO `messages_chatmessage` VALUES ('008ac6775bde432793f629623394fc2a', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'A1CHCM8+MGAkzp5z+Sm1fjdSwekM6g==', '', '', 0, 0, '2026-03-14 03:09:27.712081', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'a8wgPBwSNEx5bvkkAv32tLeugA6zg//Dy/4F3ejANT7jt46GVKKGdhnisQqNwsfq+sdIopv7QY3WZ5PaKluphhwRPLS4CVkV2+7td0XMd8l2gSG3X9pHd73x7ffJl4YjzcM+HdfNgk+UDKDGeRHEJlbGrNo2Tn4bXijXdUnmUI2yD8nxmy56QL2MXaPMVi+rZCt++VMzYRwe1feTQ3PD7B1tanICQHj+eMLpb9F/nu4bfTXkGiMWLjTg5o7+FVTHF2rlULSPgS+pcQ+9OsNUPKsYIYJfl7xoO+ohKxru/8RDyFQKPkTOfBUmu4GcSJ4xhZ4cxIntUMcMs11M3ESbTQ==', 'AES-256-GCM', 'e9HlCkdRgRNC3whA', '{}');
INSERT INTO `messages_chatmessage` VALUES ('01e96149a41f4d0386b68882deb6e7ab', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'xqzoYBCDo8o+Ppz84lXXpdjyXv3hsw==', '', '', 0, 0, '2026-03-14 00:59:05.757789', 0, '07743ec062354897906932ed129783ea', 'IO+iUP4Kh42t0njNlfAYS0veBN/V450K8cVrnU+7geJJM8crKwGfyDuf0GxYfp833cj18+uL/XrZepPUsowTQm4m2AcdGUoQH/KNYGageapR3iaojWJ/LE/ss3fQAKfxGYao5nJP7/vWjU12hEqUeQxoSrdr2gFuurZ79oan80o4Fn6IB5QERc9Z2lIsZygq1iWDzP4Ctw6y2hi35wyXZM1uQneOSVG5L8VOVUZDogrX0Ai2kHk0i4l223q5t0u9NZl07O4Kqutb0lAGF9JnqHhpmQI74IDpzYvm9MfgmLYHSCNbhyorh2Ht2uSV3ogXNkla+TUvn49xwAe+IEEFbA==', 'AES-256-GCM', 'H7BaXekfKHPjstlL', '{}');
INSERT INTO `messages_chatmessage` VALUES ('02002f738bb44b799e46521b512c2ce5', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'text', '212MsRhcnjzISP295naORd6hrtA=', '', '', 0, 0, '2026-03-07 07:19:27.802046', 0, '07743ec062354897906932ed129783ea', 'lp9qx6pjFHpbi9O2oKFSZz8AUDRp99ErRoPjyqB931C6i18/T4NY3y+LvvS1TZZbfUgt6hCw+GqNyryef+X532I52v2lqjaWY+WL6ELPDS/udFePC1iT6zSwAaHSZXiNsEtgBgt+cP8zCfU6If8rt/S6Lt+m0LYUgRN3vhcZA05VZe0b93Vu+fXzpMXTTyjDU471HZ6qid0E25+y6hwu6s+zZYBmpZ8sC7oj/xrDH7Zn5ZrEQqUWhlC4kA5ECz+0HBoSDoNTVwQDY33Qynqnoh6r4qikg90cOGv7ssQBrgtCT1xKxOHI67TmHm0WWiF+rsQFGBtJxGJcoWIggxDnYw==', 'AES-256-GCM', 'uR/CbId+fzPe+p8j', '{}');
INSERT INTO `messages_chatmessage` VALUES ('124abac1ca0f4b48b3705caff26d93da', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'text', 'nAQ0bf2VaBg1IVq1Y+3P9QbRQljSmg==', '', '', 0, 0, '2026-03-07 07:19:03.803985', 0, '07743ec062354897906932ed129783ea', 'Vb5aUG/gDvlwazoe3Wsrn/Tkzik17LihUTJXC2Rjp3nG4KPUF4osIQp+iUtXz3v9/zBEDA7Gxx/SCg566GSZEMEAxC+ZLt+ahJ4XuQ2kb8PxeZXdZo14Xdko/YxhoCxk0LvlzOPRrX/zmNB2fG5S8Y0V5kZFsBgI7+gttb/o7cKGvcDgRJXwlXxOjIgw+N6V7P7+V1Iglt+g3KeW7zo7S3Imbr2eAJsCSC5HnkppPRftyKEVbhOkjneKBBbBTEFGRvRNRq8pJE/cc0gHgnKH4TPsxdel4swE+s1YX9/c1xnlE2ppveZLIJlOrxnxqI5uN0UbZtR/suyI+H5vDMZRyA==', 'AES-256-GCM', 'AIQbNZVJhQfPevGe', '{}');
INSERT INTO `messages_chatmessage` VALUES ('129fd3d908204250971ec5a3273d6933', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', '4OsUArsqbmdGRkYKavkd2wMeog==', '', '', 0, 0, '2026-03-14 02:45:02.129916', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'jDueKGxTw3GCFCIj9aNr5hj15lSV8uZNicF9V1+i0Cdxp/xmim3VjjSEO5i1KY9NRFt3SWTid4kJsawLrkTDC3yHRxPnDTOm/nndYuIGtWwdpBEo4WuCh1X0gzvFIPzs7vUqEtuLcJgRFasX6rjH2P9rGiAM7fk+yzBIJkkz+lKGzlXCYB30Nl6QKgSCQQbDNpyk1hLoUor8R4e2TfAMyyZXzueIE+stqVOVhOwZuq8YvwSpFzA7tkH4STLBqygPpEXeGvy0XYSzf3SrVdrxQFkMqr+YxF51LbyBkb2E27ILUAWVNssxdBH6EPy8OWI6NndTS80P8HNhC+AUTs6HhA==', 'AES-256-GCM', 'NtPakGRwlh7ubD6q', '{}');
INSERT INTO `messages_chatmessage` VALUES ('197b51d1c27048528a6e805809e663db', 'private', 'c2884e1b20454f01a7d8dd48449b411f', 'text', 'knqGAOl32gHYMoG3Wkx3Sj+AMA==', '', '', 0, 0, '2026-04-02 11:20:02.187535', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'hg8A5SYuEaE24wOOFqEWRg6TfplKSdyZYmvrvy7rvPyzF1g2B73jWS2ECFL7puktx78eGgx8ich4/qWNc2NpXdwU/DbiddGPsUsL9cnGiBi8yAKWEkyWOAD4k3BVeR+7gwhsARHoWUPWYdl4jdAcEB+OlJ8Pb7Hm/38xZLw7fji9eL7z2mDklG2ZkVE57n8XgYTL8Xg4HVwmKL9D8Uux+NNALzradmuUNra7zNQXexnr78RtQCECg8lQgcSx4suimJyCRo8yB2g97T0YfarT6wBLbHZdS5ilAY+8VjSJ5+WLejzxIBTnSKPVJC8E+1h/TEKVmD4rSbFBOaWNgbb/eQ==', 'AES-256-GCM', 'j5IqIKtISgNTdGzY', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"Q5yfu/hIYZ3itHYi9SbF8e/imNDseR0B+NbmNeOeOKfLjPAUfV1xjGXlobw3JWYn8thnUgfGZy8hpFfKUQRr3vStMRxwgzge60nYAfIy4Jl44B4xyLV7TPzmK/LXvs+d+x29gZsTeJrnAL4kcXEtbZwID3l7SkJCxwJRn3de4INUkUkzi7OpuzEpvWqKs7PlhtbtkWjbt8kV10+pGdj6hXFtOXv+1ReLK05YWPIugawVNgRRKaXcw7VN0RF8mMsDfNRUpwJneIWs+IreViOrM7MgIpIU5MKkpfUrFWWbWIrXnTxMExAG6DM6Ldxd+Ehv6xQn3LlNGdat8x2efoS8GA==\", \"c2884e1b-2045-4f01-a7d8-dd48449b411f\": \"hg8A5SYuEaE24wOOFqEWRg6TfplKSdyZYmvrvy7rvPyzF1g2B73jWS2ECFL7puktx78eGgx8ich4/qWNc2NpXdwU/DbiddGPsUsL9cnGiBi8yAKWEkyWOAD4k3BVeR+7gwhsARHoWUPWYdl4jdAcEB+OlJ8Pb7Hm/38xZLw7fji9eL7z2mDklG2ZkVE57n8XgYTL8Xg4HVwmKL9D8Uux+NNALzradmuUNra7zNQXexnr78RtQCECg8lQgcSx4suimJyCRo8yB2g97T0YfarT6wBLbHZdS5ilAY+8VjSJ5+WLejzxIBTnSKPVJC8E+1h/TEKVmD4rSbFBOaWNgbb/eQ==\"}');
INSERT INTO `messages_chatmessage` VALUES ('1a1719bd69d943f6843bedae2c7f3dad', 'private', '5d036e9cd05e4b29b86f7b5790d5b721', 'file', 'src.txt', '/media/chat_files/2026/04/27/b85276ec-9542-4f3f-a75b-6c2408167f81.txt', 'src.txt', 3492, 0, '2026-04-27 20:35:32.690538', 0, '30b31533677d47c39f300d22d0b290c7', 'vmFqs/hpwmQSpte760oRQhdKKzkOTJGQRoFseTaN3zmGrLtrqPEBslvA3gquh38g8xOUHv4yay73C4hicXtpF6X+osoTZRPy0lWqqFXvNtff2lrT2gw7Igjd+u3K8E3Qqa2uT7OHQXtaEsdxOfUDiVKwH1Li7dR5i5APecYvp+ZEt42KdSV09D4jPUllHhRb+5K3HoZnZRlbss/U4vbiGH399IbmGROqqCA4Rvm6iUwBs18af8Iin7ZurlncNUBc4ddSzhuF1MT8aJ1GtM2m/qSyaZAXXDV+57e5KATWoVFHjE9gKxmkaik50ET9vbcC5ubBN+x4h0YWYQALIGOMWw==', 'AES-256-GCM', 'f+zVTeu19MHkNNrR', '{}');
INSERT INTO `messages_chatmessage` VALUES ('1c37549b98f74fc09713b933b3336cf7', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'U0l+5yFsLKuF+Xx104bG/XJoNHD/3A==', '', '', 0, 0, '2026-04-02 11:08:48.669539', 0, 'c2884e1b20454f01a7d8dd48449b411f', 'FoyC6/g7hOaqYd/I+V6Upqjkkx2g2dlC2ul7TmZa1mUe3mq9ngLTjD19O0IKpsCxxEXkAQL2xtAt3hVfjnLVgwep6+DdJQQ9siS8jniIzKK2pd53DZ6s6lO6LD2wTq93VHnp8NABlMIe86e3HP4+m08GUlVO4AA02Y1iLWoRkVh0jh/2DroTMDf5Pzms0rI4r7Qsv3bAUUGy2kwlLGQaOcnOw7F4IpY5qHva14oMbembV3w3dg/0o907fB63fLu2Ozf7pfRF98zIjILUL2OtCrGqwhhG8x+SpyuW4qMpGSOQQDanlC2WRa8GNWaPYt7DkUMUlf9xBVVmkpyg3A5eoQ==', 'AES-256-GCM', '/6ezO01VafV10TKw', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"FoyC6/g7hOaqYd/I+V6Upqjkkx2g2dlC2ul7TmZa1mUe3mq9ngLTjD19O0IKpsCxxEXkAQL2xtAt3hVfjnLVgwep6+DdJQQ9siS8jniIzKK2pd53DZ6s6lO6LD2wTq93VHnp8NABlMIe86e3HP4+m08GUlVO4AA02Y1iLWoRkVh0jh/2DroTMDf5Pzms0rI4r7Qsv3bAUUGy2kwlLGQaOcnOw7F4IpY5qHva14oMbembV3w3dg/0o907fB63fLu2Ozf7pfRF98zIjILUL2OtCrGqwhhG8x+SpyuW4qMpGSOQQDanlC2WRa8GNWaPYt7DkUMUlf9xBVVmkpyg3A5eoQ==\", \"c2884e1b-2045-4f01-a7d8-dd48449b411f\": \"JdLpkt/4mBKT2xbV2jGCPCuOhqm83vNoAU0TTAH2eIQr1WkMtfusM8qajgx2KEyskrETn9EZq097HHO8lZgRWLvI8sffcw1cB26uh/c3oN20XcssbOwdLSBS7iiD8aasYKtd31c/RBgt503ynaqWlGaXPYBwd9y+iWKVC2XFE56RBPGQZazQzPtvYlY7bey7iey5ulh+imKiHVi8CoMXXfMt/B6G7fj3Qnm7IsewscZB1pwKrdEXYW+ozFqIAAYY89e97MZQnOaIcVFRLDL0xkHJSUKo83/93KwED2/lK6+po95wqraJ6L/ii+rVghZOa/ppE4VVeFPAztxCi4eLgQ==\"}');
INSERT INTO `messages_chatmessage` VALUES ('1c8975ae2ba54c3f9ea398960728a572', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'G8oonNYTbICi0hFM+pwDRQEaAVzZLg==', '', '', 0, 0, '2026-03-14 03:47:36.054172', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'hNDzPB39Q9T/PvzMBToawlGT42zF8rWTpIWVRXuQGZfzuOQ5uS/T720FAph09wuchizG/UIAX5TeG3t8U2HfJ96+NI63yChRiWzyryBKJJj2qvax3uvyjXsL+uDLK5jtsOPIM6fJWey5ZSt051LOvJSQWkrEueaY9C9/LO1+eYmeETpucOgCRE1gg1l0e1UKyJ28cllJPJqIASH9qufx1PzVF/tqK92QNTAqtnyDRyBfYMDnR4xuTYLNj+luyq+zSHzc9YSfbjCO5PLy0jYL2xOs0XY5tVBxGSC9Gp6enc3kVa9XBYmXBWKMeLZ3xiu38HF77e6ttJo5Uo2Wb8eBnA==', 'AES-256-GCM', 'aPqtCxyu/bwcE5b9', '{}');
INSERT INTO `messages_chatmessage` VALUES ('2a39071e7927433588369a3b9502c678', 'group', '540c7a09102d4c5999c37201750ea1c0', 'text', 'n8NpLh2ymGdYZPelfh9HordoXgNx8g==', '', '', 0, 0, '2026-04-27 20:36:26.113495', 0, '30b31533677d47c39f300d22d0b290c7', '', 'AES-256-GCM', 'sT2PnbbFXhV9Xp3G', '{\"30b31533-677d-47c3-9f30-0d22d0b290c7\": \"FqleowsCmpOu6Qou+8pQqEhpCWJD5RY2d462H+PwFacD7FM99kyYkf/LbKxpfo5Y1ZCejwK6avzU8FsKF1YTIzW33+3HwE0pkPK373vrNhBxuvTsJlOgQ2pnGmVqGQIoO/2B1LRE4smx8XUkkNrBZJiAnj1rpf2r779uNqtgFqfHyDFFw+MZ4I+s4QDqO76qC7c+frODxa0XUyiguNbpLZ/hAuvyugTjUOOKjNLMcnQjzslNIYE7i2phn9d2RTyEfX/Swa2Boz0qkXi+YAitVgkTrkzdjyX7OBYJ09iAO6qycD4qXSW7ThwBHEQTBDfFGByiFDOzyjv4T1QorPgpyw==\", \"5d036e9c-d05e-4b29-b86f-7b5790d5b721\": \"e01vZwVUDhCp9MWrH5S8AxR9lXM9VPot4xKw+fBj2ToIm80NXUtgtyQB0Ze9rDs8yPVa0iMBNt1Ua9YOuPqsRDz4QJvRpWXjPNggDtJA8Av0t+adg6ZG6two0tvvLcxts+FuddsxN/Tu/tLbR56+uUbMg68yIDtCeHU5OPogzPYIvb02BnrmYjuHUpoowg2y33879s0XCkFJDAbuiOIaOUie8/xM6MG+6Js3m+nDtQVSMsntpAzTNBom/1ceAE8bDxDShuyHOpUvUm9O8gp6GzrjmtLKka5xoRh2Qa8/4gLrPiawY9sO2AsBuTQ38WH6vleYtJOdaoSYUAM9pqtpDw==\"}');
INSERT INTO `messages_chatmessage` VALUES ('2c8ea975c3ec4a2f903bf32e59ec6b42', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'text', 'KD9ufstygEAJmHHxi5UqNUdDkQ==', '', '', 0, 0, '2026-03-14 02:06:24.846554', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'QLYU6OODQPKgFSySPUJRBGNvgHemn84yqoPKI7VIZ0KvZUh4mAfpeg7VWeqh0ZinGmMyrNsMJmZbgsAG8M7WqIPzGY2jlh6kxW4jv/kEo34V2l8F7IvMd3zYK28TtnJhTwb3bS0teWLxcdT9ipkHkln6sJmKylSevva7NGa4MNCWm/6qED/81Y9zN0NxszZ2o8O+Ik8/TtD9dkVnc+8I8nFq1Y6Yixq9N9yWAF1UjCLLGWMVD597io/M0jmrLwu1xzQ/Ji49M9eBESmICwMvU0XHYvbG3it9Oz6J7q5JaSz6r+ev+4RblCINwmQtzW7eqaGbwAUrtfKLx2rT8+XIQg==', 'AES-256-GCM', 'ERM37KE4WWHc23ID', '{}');
INSERT INTO `messages_chatmessage` VALUES ('3619d21caffa4c62acc25ea2c103ce3b', 'private', 'c2884e1b20454f01a7d8dd48449b411f', 'file', 'DC54073B-B7BC-43de-A50D-FF05C93DF7FE.png', '/media/chat_files/2026/04/02/095bbb75-6000-4c90-8bad-eebf24819bd1.png', 'DC54073B-B7BC-43de-A50D-FF05C93DF7FE.png', 130699, 0, '2026-04-02 22:54:15.552703', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'nxWtjz9thsq8KtCN+pZtlVmJIO+PQZD1ev1TAun389NZD1or7WXYl9RWdsdLxlcTBFBCB67ZWtCNow0wH7CSxrX2z6aQenlpYpO2V9OVXUZVU+4/cPP7PeosmNfra71r5+Vv90zSZhSvo+A6TTG4Bk3YucHxIZ36rBTUNI0mgUnuzzDbSESYTnQoSpAvjSrlFsb02BWBT1H0GmVt4WL2ygL0YUXqb9+wzX1BicS3ZiqApKqj3PvWNg07ayilVppE8vRnHKQohsJ2tr25mXUCWWSx8mNhpu/9KY953hMEuyUQpush+q7KCGXVf23cIpAxFaAsJuRnUvymaS3YlZhqsQ==', 'AES-256-GCM', 'V3bfLnVZulvkoCxj', '{}');
INSERT INTO `messages_chatmessage` VALUES ('419da7cef7694316aac4cfb74e53bb55', 'group', '540c7a09102d4c5999c37201750ea1c0', 'text', 'LkzrndmNYFJx5RVUDqmZ760DWQ==', '', '', 0, 0, '2026-04-27 21:05:39.740537', 0, '30b31533677d47c39f300d22d0b290c7', '', 'AES-256-GCM', '/hovNUkum4jUujWe', '{\"30b31533-677d-47c3-9f30-0d22d0b290c7\": \"lRUJ1XEvs3cgE8BdrIdeRcgiVMx6dgGJMToQBE94C+oLVH5XMpLJBfVc5ewFpdhO1eORyQK7S59QzVWWjz9OBQ3lCSgpiAz3MnL5D7FdmNmt21P1mFeBJGR+rlm4P2AcQwsCTREILsyMifas6CYJyOptdhj3LXXH26MxqlPTnd1BWTa1Oau3kYKFI3RGPqe4HcUALmcymzMdD95zmAK8sVUyQh5v/rRYLl/jwOjWbakMsRvBAyBCA2R+zv1frG8OO0930Pi8OdmWlSTM90t6hvEKtOK1LLErgQhmTUI/PYO+7Nn9aOdjO9RJ9NvLGOVXlBspXER+yCTqSwol37oYfA==\", \"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"hn/0Bm6DUjfdrwfx/B0iLLlrcXrnBhM7WPxFKqebz29Y1rrQHO/vpOX0Kl/p/e8UWs5FNwgzXIsOJPi4/rKL0bBS6hqkAG7Ixa9WTSqyJqeTDe1f7kdkvlrTgQoEJtCKNl+G0nCwXkBJf5dUhdY8MquN5YRLTZZCzAkUI1Kx7CTQuxug0YR7J518PIOqHwc7MRBS5NANEQM3LwuU4F/0d5uzu1aN2FDh1fp9G3TBP2dXmiGYKM9hlOgsgpAJhr/ZhK4zOeccGOquT/rf6TjA6pSG36LccSDRzIkr//LK1A1nMWG3qjGTBmTCvkCdkoFTZjhAdxa8qoeU+ZTuornyCA==\", \"5d036e9c-d05e-4b29-b86f-7b5790d5b721\": \"sxRyMm8YUwnvPk4TNlba9LtepLohhyzLaoL9fC2MaLzkzIvNrqk1Xpg1s0MbI7yaVHnsc2Q0RC1Dbp+cehPAcO86FVZ3R9Xmccwea+lu1i5wPrVY6nei1ZJFjy1m1RImq28BGMdA1XnRUH2HbAFXzEdydfl4LfAqc7TABO3bBxYDyotXc2GvCynDLSiD635Dkg6UvFRA/hd/0ATltd/5QzQjihveAR0hx6kUzdAtXU31VsEShFkU7uewzdUp9cPZmOXcNk81MNxAxCD1ycW88qcjWoZbRVJIFVuFJCoFHVwL3bW08vj3XeccbCn8AIwNLhYYwzg15FmJK7+orF1J0Q==\"}');
INSERT INTO `messages_chatmessage` VALUES ('41f522784615469e8687f249157e9273', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'file', 'requirements.txt', '/media/chat_files/2026/03/14/449c9fd0-6c1e-4e2e-8482-c00b99fb49b8.txt', 'requirements.txt', 123, 0, '2026-03-14 03:20:26.017837', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('45cb0c896cf34979b1f9707c9e6734c1', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', 'Mbn7GN7aVl/FhAohit7R15Q=', '', '', 0, 0, '2026-03-14 02:12:23.461678', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'm8bEK2D+4cV0AKS9rIeI3RNPvbulNxMFDibKt8v49ujI2bFqRrLkzBnS/+1XdZdpcV5c2jocVeanWDynlMewO7B7oEKorXcTO1lDCt9FHkAkOVuUFKLY5YrzM5EsIPqhoMyRO+1Evm0t2riZ8Me3kIWv/wfOn7YHyia4O3mciMmWyzJhvKNrRQC26/kn7yLL9vhfW7P1ZWhHVi5VWD85hajm1WYtoU5V6l+FrRYveuVSgfaDopEMnhtWkqiHsEYirCPiZ093C/lb/F5HQhM6RCJbToLQP27aInlSdrXZgZeealG0Gei8KzhbseuPDg/lcLGPotEscMLbS+5v37b5WA==', 'AES-256-GCM', 'oUjBMnkYu1xYr76I', '{}');
INSERT INTO `messages_chatmessage` VALUES ('51a9744246e44daabe5bb12f6955a4e9', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', 'A1RIVdcA0lZT6YqR4xksN9kw2ZE4iA==', '', '', 0, 0, '2026-03-14 03:08:15.186113', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'tuKemzXJ5X7JUrBLeZddjDg2t4qH5F25VMwnEVIBr7P2GJl+xDmvwXS8RYoR+MCLFrQ9WkaU+GiNWxp8N+u6cjQZnVH+w5onDKVUx9Ut9sfki0luSnTGBcAbelUE7Ds6P8fNHAO5CPuR34W8wzmfEFt0T3gnsaEgOJZ57N+avQVa1MxQr1fRaNoC6jUpCi7K6GjjZwj4l9JqMLAWYcGHgxTh6oFGKnvti3+Ul3GXevvK0uo842gxlzJJcR33Qns0yrK/UwoJnR1bIrepzL9C3jdt7ouIi0mB6nSirMkomtJajZ2K7M6NAYvu9/jNL5VWj7/Oybo7NpFtid7n4MB7kw==', 'AES-256-GCM', '4MyZHDUnKiZmOLn7', '{}');
INSERT INTO `messages_chatmessage` VALUES ('5a45823cec2542f08d2cfdee61efd628', 'private', '07743ec062354897906932ed129783ea', 'text', 'ruk4rNIICluEScaAmgUnyzApwvCRTg==', '', '', 0, 0, '2026-03-14 02:13:16.754570', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'RpBiJbxILM31uHrOhFn9aSxXHSQ5Bb1Vu4g+UAzs/bjLOVznUg4Jp8u6HQNqtKG05DFPQOPJgNUqwPAVTi7ZUdNhPlcX9GhBtN3An1YdKR0eHHBuORkKHJlmOGyT4VpThFXjuxcGnRViHYbR2oEfkJl04kiKlb7VVvLmI73l1OFnbPEtX4Ua4onEM8H40N74pnHI3KM/vBeeyccWPtj32IHeUFFB3cNaNkmULw9zhi9mnd7wlm0U9FNXjS2Jl78Uc3fxoY2I6PnEq/+AjUyinOFMbP+VZnbCflKsywI7n4zMZb5wP6ZAa++bVk72+158isIa2e0rZ7Vjvo2hmghlxw==', 'AES-256-GCM', 'TYqhlAOZ+rVaJ9R/', '{}');
INSERT INTO `messages_chatmessage` VALUES ('5c200de370bd4278a7d5d1ab1a0ba323', 'private', '07743ec062354897906932ed129783ea', 'text', 'yoW4diwlGaWtgu/KjxZQ+MBIUud6vQ==', '', '', 0, 0, '2026-03-07 07:19:10.134477', 0, '0d76f6f4282e44ee8385fc1228f980e1', 'BnvRN4KfVVUkMfkNwR1P/EN4Jcygq43PECH2LZMlBzn1OMsPxhtTO5fatEen+BEuikzWTjBMsrftGeIkun/x11zrcKNKP4e68i8VqeK419P3SaglucsIzTAG+q4oNiw51sjP+U9n/XztuD4sR9nd+LW0fTOqf7bqeKQDm0flrQuQoUSTZzztJsNJ9Tq8Q6KQtmNnu+5SQuu5CwhRMn1xa5LP/QP1SqrySXTG0cjgGacfGbF7PJuRDXCMVvUCuKWsmC3gOYM68F9/HFwx5kTo+D0+prrej126fqevJXMxVdpt6NXMzQXL/yZPvk53+9M8DE2M0bRqQOcffPoDsZDNyw==', 'AES-256-GCM', 'OFbwIt2v5r+dmM4T', '{}');
INSERT INTO `messages_chatmessage` VALUES ('64aab7e7319f4fec80767e238bf064c9', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'file', 'requirements.txt', '/media/chat_files/2026/03/14/a5f924f9-8c18-4028-b839-3f550a7ecb77.txt', 'requirements.txt', 123, 0, '2026-03-14 02:09:04.724501', 0, '5c3c6944dbcc45b4943712d83c52f3cd', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('6553c59494a34c1a920001596c5e701d', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'file', 'requirements.txt', '/media/chat_files/2026/03/14/d822dbd8-be5c-4beb-beff-91a336ff0ea0.txt', 'requirements.txt', 123, 0, '2026-03-14 02:11:37.140809', 0, '5c3c6944dbcc45b4943712d83c52f3cd', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('66d94646196a49eea330172eec46ef8a', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', 'AOkJnrIj0XxUN0zzlIoePU5O1WgDxg==', '', '', 0, 0, '2026-03-14 03:18:16.873675', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'tVl8tenfz8oCJs1eD5NRH1lTlPbl+DmhKi14cQJalkmiN9Tpc9Nq4a2wuFw5EQhqXa4SiXiYQXEYA0qdVa0yC0w9P/hAYpVItt4ZNX5ozaWs8bKuAmycxPHiPzV1VW/7sGn2VSs78dJH//bFbjmcOBD+jqUnDJVt9FJlEJxOaJSktzr4N2d5+8zfA+xhAN6WdtOBImK3BGCeeYMrFmWyHkzSi8Mu3atx3q9SPLlu94k8QVRbIue9fYEBkEjZ6YO4jr/q00B+a5fk5vMrnNDRkGfn8HbRbRDkS7lo0F7J7Mx3IVMy9HQQQmz26NF4fbJmiilUeXz1pnEos5i35arxww==', 'AES-256-GCM', 'qjQJscV5qHYFycZ3', '{}');
INSERT INTO `messages_chatmessage` VALUES ('70153a349ab34d00b83ae6cca6bd661f', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'file', 'requirements.txt', '/media/chat_files/2026/03/14/98fb5c78-7940-4f20-99ed-743e300d11ad.txt', 'requirements.txt', 123, 0, '2026-03-14 03:09:16.094653', 0, '5c3c6944dbcc45b4943712d83c52f3cd', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('7258ad1619db4ceba9608a6adacedc48', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'YGfpVJ0Z4Bk2/7ECNZXAEwE4zSQ=', '', '', 0, 0, '2026-03-14 02:11:34.171048', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'DU/n2abFCa5BsiZPgzflv9c0b8mvRzr+xcYY2JPGa+Rx4IOnnzK1FjqSnlGMT6obEkv1KfR6Ow1n9z0jPint9amkQJlTnIGJyQoevhlPdQx1FQlYHhMHawejfOfj9SXOS9JrTCWSoNIWrRvEpDkHzx+aVlo2TL+gy8R5LwMUQNapRfpHtCJdDAWd2WCQzwejcqFCPMqn94e0mXjKHSEMmUSzDcVVdqyPWh0qtEinzF98TO/IZtnvdypjkq3P68SaBhU5m/CzDauPwtUER96aoFFSuKZsDZpDqRz2fv5qXdz/uFZCPLBb2sWRzJNSvaMqPJTShzIJVezrnkrAOE8bUA==', 'AES-256-GCM', 'gG/dIMqmPlFB/ZdC', '{}');
INSERT INTO `messages_chatmessage` VALUES ('73abaafbe41f4a6197d7e0cb7b24142d', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', '9vpzyY0bdkDpb4tfBQpaooh+ryI=', '', '', 0, 0, '2026-03-14 00:55:37.803060', 0, '07743ec062354897906932ed129783ea', 'AGn1kx/MAmEj+tvFNQBFq904/L7C95sPsr5d3JXkhNfFOs0ev5na4lPoxZiORq3qXqB6ucp2LuLmFiItc2u4g1zMreDeZfvsj1hQRrldcCEeeS08Ux4oNFMERvMIzXlGQEV81759RKN5lfrHT6Gy1xJDOpJgMjNpdx3qJdvPu63j73wD5/w5fNMJ1wQmwC5QyyLU55q1tCuQzZymmGpn/xKbY/UDeMemxuPasJfcGlzQyak14lEb9FeV7qEPiLaQcJeEG+9bl+qfd6v48g9eRddgI68BV/ELogW5qnyL+cxaGKnOLsHozVqtpQco6wJFJ8X0zKbLiet5ZxrK01YLkQ==', 'AES-256-GCM', 'f/3/dRrAGkeXDmDC', '{}');
INSERT INTO `messages_chatmessage` VALUES ('76bf47ebc823438ebede78d8d5567528', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'swqxRLSvE3zwBcQY8RsQz5VJrw==', '', '', 0, 0, '2026-03-14 03:34:02.227149', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'OGdCLLTuu6lQtmig1t3Yfvrmup59b2xEcs9S5ZKulhl++1CwXxGb3GmzfOi3LBuRefYAbdksrVFER2AGdXNKKQrxzuXFkn50d76WDwxU7jzEWoc8a18v7j/rZlj5lOyw6j5c5N+14zgnjarkUWXmIysMu3v1yN59Mdcm/0X7uNBAJohCbfop60GUSUX4DJvftWZoL0QavVYsq2g/jh8EmNxN1Ew2OSbthte0+gG4+k7lWMPe+ipLrz5DB3lD7qPzLTrNH4dPbfaIhBOmHIY+5QlMhR3A8BuemcfvmatuA3koU2aONYIeXVQRf1uEG8EOt7gqu088zv+rYKtrrbS8OA==', 'AES-256-GCM', '8yopNMXVjaygsjew', '{}');
INSERT INTO `messages_chatmessage` VALUES ('780054573555437eb2b632aa0acca917', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', 'T0kZZvXcI+eauWbgtaawDcyHxQ==', '', '', 0, 0, '2026-04-27 22:07:44.180076', 0, 'f8372daec88d43c8af3e4456180c0fbb', 'DzYyBzxdrFAvwp1WcoXbil60cHnARgSfh/PcCDg2RnNAjH8IUi+j1dEVGUOIccb1ZsTsleuB4tGNwAigki87h0k1+x8DR67RjC8qY8DgfhbitNeXY+iyWo4sLfNf5XaOIi/ESgW1pmK2y8FdPn7ynRHPmYfLQNzmnsLdvoglF5/B8rGwa/mMFyKb5Vt9BCf3CkFDUW63WhOjbhGWOeMMS9oob0D+mAWxShXvwnmNd7oCx9cEbsXrm512Ew/WwJJrUcBLeHgkXKZA5n2T5taBJWV9bYBWfIRPh2ado8skCOAOrNtDgVGZEcvAAX0BjBpNzu3hjqxyKVlB6/ioT72gQA==', 'AES-256-GCM', 'd8uHCOZI+fyXuGA6', '{\"5c3c6944-dbcc-45b4-9437-12d83c52f3cd\": \"DzYyBzxdrFAvwp1WcoXbil60cHnARgSfh/PcCDg2RnNAjH8IUi+j1dEVGUOIccb1ZsTsleuB4tGNwAigki87h0k1+x8DR67RjC8qY8DgfhbitNeXY+iyWo4sLfNf5XaOIi/ESgW1pmK2y8FdPn7ynRHPmYfLQNzmnsLdvoglF5/B8rGwa/mMFyKb5Vt9BCf3CkFDUW63WhOjbhGWOeMMS9oob0D+mAWxShXvwnmNd7oCx9cEbsXrm512Ew/WwJJrUcBLeHgkXKZA5n2T5taBJWV9bYBWfIRPh2ado8skCOAOrNtDgVGZEcvAAX0BjBpNzu3hjqxyKVlB6/ioT72gQA==\", \"f8372dae-c88d-43c8-af3e-4456180c0fbb\": \"I7WB7t6jjQASNPXgmvaw2jtL5kjk+LaQOAen5B9rAqTrfPScmEnY28KZZUzfes23fr9wb/GniE8LlqoQ6vXgAjt2lNOwT/2+UkvowX5wmek+tQVjRYTyVCq72Awkax1Z70Q4ZyDkoD7uhI4MawCw38Sh654MiJWrkfcpHlYHwBaAlS5e/S+zzqZTcd6kpgPnmOoRgOowvSeen801VRWagETHUhPY4An2OCvtH9b9HRxbrLccQHKAQZq/O3kElZTUvJAyiAYruXdpItkn5JfLSFwPZ68tFnECmtbyQKODjR7tpUiUVpaX4p8EG7ubhT4QpkucJvXDs2osKiY5eLbIGQ==\"}');
INSERT INTO `messages_chatmessage` VALUES ('80073633c7f540598a72ca7f94358438', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'Nt3QAMrr1jbTq02MRYLGUM1DZA==', '', '', 0, 0, '2026-03-14 03:47:16.526715', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'QyrM3d0U14TEoGkWp8A4KpD+oPaAGJUIr6oNRhPKmltmIh3XyhlIaO/Ny9jAUpp71OiLqui3/pD6XmisCSM4fJmkTFOLzP/p6P4v05kNVBA1gNXrPnY03XtJIugfscEyRYqrCGyE/lQOqjQeJ36brr259Y5RAIX6ow8zjym190cjvzw3sE18Xx/qwevUgePcYxmaORJPmPm6VDflqbnWHRpk81ozN21lH3jCxbBj11knGZ7X34fAIabUi3quP4I3FJp1JID+GBfhuP4pATH8aq824K3hYFajUByu1CLGIlg86z8OAmD07ywP2aGdGLD4rp2+U6v1nSqllPrp7nSrsw==', 'AES-256-GCM', 'XRqE2yPyaPExTXTw', '{}');
INSERT INTO `messages_chatmessage` VALUES ('88325c4de7854076986744fc61e4ccf7', 'private', 'df512df254a74d96b51281693c10653b', 'text', '你好，B用户！', '', '', 0, 0, '2026-02-28 03:16:28.019413', 0, '9b7c987b18534abaa184f244c2434f26', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('8b3650299b644dc4a140922ab0bd91cd', 'private', 'c2884e1b20454f01a7d8dd48449b411f', 'file', '22016022202-马丁丁-实践报告.docx', '/media/chat_files/2026/04/02/511372fb-7190-41c4-ad2f-c85bc8a6b2b4.docx', '22016022202-马丁丁-实践报告.docx', 318949, 0, '2026-04-02 11:24:16.509510', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'eo8q3MEqtF5FbGz9fsVwCaKOFQvvqmwHiovZTutgRTQ2OIIPeWXBpw3ABJ2uThI/BYos0hVCyveXXVPWmrdueVCMkprDx0An9DvOXAXEtlqH/kAI79qN7m1fKqjZBDTAamuquXtRe/1FtFt36ZVnfBIlN7zBlkMNyXGCm88q8UaH2SbFM/Q0GHWrb5m9XTFtyL+8bEQ6Ufltv081qz6qZ3nlx9rrUssgR4NOc37GQePeRJoX75Plyk1SZ78AHCB4dpwka6X4drhFFuBQr7gylrRpTqDj4POLcsXMCznPOE/+Qoh/3SueEO0omXkhZLCXQPWXXKGL0Cyj6B2hV988aQ==', 'AES-256-GCM', 'vyocwA4jWN3xp2g/', '{}');
INSERT INTO `messages_chatmessage` VALUES ('8b66885946694b4db908409a95ffa063', 'private', '5d036e9cd05e4b29b86f7b5790d5b721', 'text', '00EBOBKlEyoQLQosc+ENIlIN0/du9w==', '', '', 0, 0, '2026-04-27 20:35:11.083341', 0, '30b31533677d47c39f300d22d0b290c7', 'wepaDGTNjh6mb8+7aJZ9F6YZYTSOLq2Sen1OX55xXXrPdGQPqlbSIt8ofUDYmV0K6z2F7eSFX1Qf4SbY7PsHNW+xytAsA4xoBt650ULkCQn47Rm/o82V2HmmArGL0qdOjrNzm+mObiM37ic/YsJroFwS/Ax0x8uKE56NU5K2LxRYDR/YjCrmfiUlNhOg2qNEmFMzmaxEPXgx6r17ZwWTLH8dXUdvSb23C82OGZyK7nZcCwiYYqe/OCSUXJ6IA9gJ4NC0zsIx8g01zlimTcdsZKG7mToqB3FcQCAGs8l4HsubFT6/7nVhtA4bvs6yCo+6QNTD0Uo9Y0roZTA3iEkn1g==', 'AES-256-GCM', '+2MzjX9iVHyiMHYn', '{\"30b31533-677d-47c3-9f30-0d22d0b290c7\": \"lIngoHNFDkznzlKZc74vODiLPfcLsJrKPwba9S+Xz7DQfw1eEDsONG+Nu+eaPM+fzY2F19XASu1WyrrQDE9GybQfzJTRFjTCm3Q6D+AMsDFRAbWGxKnqwhjjFpqvQ3IwjtNWkkkx61ap1ywOS6tNO8nJ6Cy+kYUxVSB2JNPtPk9pNBW/Lb/O24YbaHlur10qnxUg9UgoMBg+yzOMoqoRHnDNzHBjLYWii0rrb7ghKeF3dja+f8kEmW2qwPVTdwp4sFysqyKrjDzCUqcH21Uu3kHl7kMxod/fn+YfdPIiXgb1EGJ8C2nQ4bcl8Hdt1v/3j627xHb5Kl9TLqeTOiSEtg==\", \"5d036e9c-d05e-4b29-b86f-7b5790d5b721\": \"wepaDGTNjh6mb8+7aJZ9F6YZYTSOLq2Sen1OX55xXXrPdGQPqlbSIt8ofUDYmV0K6z2F7eSFX1Qf4SbY7PsHNW+xytAsA4xoBt650ULkCQn47Rm/o82V2HmmArGL0qdOjrNzm+mObiM37ic/YsJroFwS/Ax0x8uKE56NU5K2LxRYDR/YjCrmfiUlNhOg2qNEmFMzmaxEPXgx6r17ZwWTLH8dXUdvSb23C82OGZyK7nZcCwiYYqe/OCSUXJ6IA9gJ4NC0zsIx8g01zlimTcdsZKG7mToqB3FcQCAGs8l4HsubFT6/7nVhtA4bvs6yCo+6QNTD0Uo9Y0roZTA3iEkn1g==\"}');
INSERT INTO `messages_chatmessage` VALUES ('906d0a6c8528401cb1ca95ef33c6ede8', 'group', '2afb0a771fb34742a69aeb19daa440f2', 'text', '8X+nQRwEtEKAerVPxTdbLefMVg==', '', '', 0, 0, '2026-04-27 22:08:25.441158', 0, 'f8372daec88d43c8af3e4456180c0fbb', '', 'AES-256-GCM', 'okvo3Lhk0a5uTiK0', '{\"5c3c6944-dbcc-45b4-9437-12d83c52f3cd\": \"c+LJe8AHAFcCE5kSUtzbFSAmmDEd58W5S7j8d/SnHX27EpDQnnbirYMgfZ99/maecpwjXSeeohTLKf/zlPiljqMA7A6rZYYwXB57OVEzb6u6H9iC482pu80N8yF3Xq/lj1I2I/uGEcpucALXklzzBhPNE6y3KZHiZ/d8pPBSLn3oR7LMmbFqQtRZ+d15mccp4tCCs6ll+KIY57r7uVJMvRaWWr0K3dLC7NInZtU1pKnObIeiYL0HK5KGBhNO4LJLKWe992g+mMqeYXCL7QGJpHw/lxg6eu3baXYU16BEK6ZU37JZA5xiboArgnwfWkpy5gIDigCY6KZaNO+YZiM7Pw==\", \"f8372dae-c88d-43c8-af3e-4456180c0fbb\": \"XvNNHJlU6ZO+KCJTIUr603+h6AKXnfxMj6VgyObtDetmewRY0NqBoPhCNNWlcs2WoV0q920pUcTjxhRJNGox3MwvUWDles1NI1P9fErIt7+4mGUaAgJvRK59gUjxo/OgkWBTck73DJT1h+Q4CzVvPrLfei5j0ULjTMWZ6CUbDnNXikY0qRJqbvregKrolfoKKzj5vkbihWm9k+JP2U/rLz0xxfDHKPYFts5O08o8q4JajyGc0NHU5H/OrykCRzLkJ60qBEXh+Rgcmas4B16PdLX55mveMClqLFWVAUlabXQBRicgbDLvS2jX5pO7KBO8mD9PIz5wgRJsoqsUpbsQbg==\"}');
INSERT INTO `messages_chatmessage` VALUES ('9dc253a34d724b499019abd4e77deaba', 'group', '1f40df22d7d3419988a005890dfc1b91', 'text', '4ahqfKB83XMq2CDrVNfLcQpl87mKvg==', '', '', 0, 0, '2026-04-02 10:23:35.395553', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', '', 'AES-256-GCM', 'V413dn1bMOaxIqsu', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"YyiOqDbE0EPjrnXgGemKiwrETcyZ2U68xJAYRfBLemGLFkawdzVYLlGrw/2ruhAFDMRkJqLIbD2XO8M+Lb1FluxJO6aifg1S1/n2LhDPr5dnInogaHG09VZK0gOYKwgymcsNT8tf0p5CwMNDmYc3jQz5DVnoEkqeJzy2wHN2EQCh8TO1kkB3bbrR7BRJcoGOdsQcWv4LhTIR9+7b+mfntjyKCsiQYEjHgst+pZzpuIdZLKJL12c997lPm3ue3ybOE6JPiwaXdd3xGbp8U3dRo09E/eAYSMpOJmfNRBhdGYOuE+XHep69mTe4LxZtJaDpz1+zx/IvZz/AtqwaivsH+Q==\", \"c2884e1b-2045-4f01-a7d8-dd48449b411f\": \"NXIHFo5an8Uuv6bGDPoYHghjazDfvu6D/als5qIx6Uhs7ewkIdUQ3/cc5qDiAY2pWnQnxZjbHMmurYf4q95YJtXVCDu6YygLT5xY79EdEb4qCZnH6p/LGmiEHTGU+Dlb/7c903rDG0Z/6ariX0mUY/zCcRyFT4DIm94GR91fJJlFadGq3/jA1EXbNJ58lgUGlgA7rUEsqAlkldCNvVlb5J8p9aw+rNVE4mmlC4Z5NCT3Y+cOTkIvygmACwSKvoua803J3ju7Apc0GXp4Hl8qT0FhoCkz8sh2pysiykkjIOd8Xwc0suNAHw4DjGnFzS+jmiCF3kY2yQPfw0YNn9wLFA==\"}');
INSERT INTO `messages_chatmessage` VALUES ('9dc508ed2df34c8cb80a3173cf3402b8', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'B3hcKICPIbJf/NFNyN5q5Jg9iuA7E/+qFv2PHTY=', '', '', 0, 0, '2026-03-14 03:34:55.764857', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'cZVxyYP3NHH0E6FK/r29NVD74EaWX/oW3XPKwjWlM3z7vJ7zIahTCop2SCogXjcIam7GIEBAd18s4JMCbN5kHEfm1T+12NbRLKMCfTDRxDLlctcy5Oi7t2htW7XL6zDHU967tcAhFy/SMshnzvrf6dplTSpCPCy9SuTfG5KEfGRYuYjiPRr5O31gxmjCkyslwVaJrcVgarc2kAZcfKnE0kEhLdjkQ8qcBQ8tSP5eP4TIALAXi1hkkBLXH0iI5Yb396AeRhiaIOQ1ZXR68pAwjWGrYJIBQM2b/15nojOFlalfZZmZVlE7qc6C9ZZlWOJUrDk4OWUE9FkzutCd+lSWog==', 'AES-256-GCM', 'Bfhzplh4mf/bL+yz', '{}');
INSERT INTO `messages_chatmessage` VALUES ('a623da02620743d7ac2b20b4ffd4c497', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'file', '001.jpg', '/media/chat_files/2026/04/02/dc6906fe-7bfc-4854-93ae-58561c5ea126.jpg', '001.jpg', 437327, 0, '2026-04-02 11:09:14.192264', 0, 'c2884e1b20454f01a7d8dd48449b411f', 'FJZv+AYJ8srNeW7Mv0cB94hQX0GTYP4/WGcw1t7kSL7Hr3p/98sV+SdqjdiFdGBomJTtTpJkgAGQuqv6rhjtNL+8LJzDT0eX8DcB3MdOq4BWJKKx7FhcC/DpHyMc3LXl+Nclzp+ZzT7KB7Pyj1O9cQvrJ2ZA10sn3r7rBFPvd25gYwIAme0kST1fBIfkXifwtZHwudFPDpvj2THkZeuY+EnNzSZNMpmyLV0wswC9SHF3q4947wAIu01S1HW2BT4oBlecDecf/HNyC/50g5DM3xY8IUs4qR1BNdmvspXywfCxvAK+5kJLZnVZUxhtMtel18TfNAmcntWMRqAPq/JEhw==', 'AES-256-GCM', 'Hevl852/x4f45xhY', '{}');
INSERT INTO `messages_chatmessage` VALUES ('a96994637846451eac6e912c91210334', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'HjSYGZXXK7d42OqsJtm2GjPnKQ==', '', '', 0, 0, '2026-04-27 19:35:24.528758', 0, '5d036e9cd05e4b29b86f7b5790d5b721', 'di2k+E26aaWx1DQGrgGgjisr5Se8A/8jaiqlvTQdLcLnRehwepZRJ1h6RfsEDSSs/NyN9g9SQv2y5bylViaJH+ReO5Ee9d2Q7xN9sRC0wvVBhnkEk6hHe+gsqPRazJelh/3FMHzJ2MnUiNrmGEYkC/D/7id2L+GVbocXbhjIRtXKyuZqpxTB4R+zmEtKkk2AMi2oGYwaMCNjkYdBVyjDsc4BvwrIltMZ5NgQ/ccQR+22GP8Nf90pKaaswA+Vy5cUMG8D54zvU1tBJ78/MlTm3P9ckQH9aWwjf0VHXnk1s5MXuoYTQykcR3KBo44+FsR7a/K5JgHGUXAVpB/7uqTOJA==', 'AES-256-GCM', 'EeoAJmz8s2y2pBkQ', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"di2k+E26aaWx1DQGrgGgjisr5Se8A/8jaiqlvTQdLcLnRehwepZRJ1h6RfsEDSSs/NyN9g9SQv2y5bylViaJH+ReO5Ee9d2Q7xN9sRC0wvVBhnkEk6hHe+gsqPRazJelh/3FMHzJ2MnUiNrmGEYkC/D/7id2L+GVbocXbhjIRtXKyuZqpxTB4R+zmEtKkk2AMi2oGYwaMCNjkYdBVyjDsc4BvwrIltMZ5NgQ/ccQR+22GP8Nf90pKaaswA+Vy5cUMG8D54zvU1tBJ78/MlTm3P9ckQH9aWwjf0VHXnk1s5MXuoYTQykcR3KBo44+FsR7a/K5JgHGUXAVpB/7uqTOJA==\", \"5d036e9c-d05e-4b29-b86f-7b5790d5b721\": \"Q60fAFDYucpUWSId8QlAifCuGyptgnDdYW3snqQF0pZfgJs4B0pJIC8HGcBaM2IRkPM+FLrckkpWbgZeuedhwcXo+nNMlsYnCSxgRXqFJUiqwdqcoNbv3BvMAwFbEzdmcSsQCATwvfGoJKIaPbLwXbjtFY5bAfVbGKhApY8T8xmW5UEkX2RofVpCLcBKXOyFDoE/rb7qxHqRKyymBjTQfaCZH+OdNGVXy2G5Lvbn1iZygUtPBRi0vBf1vaQgRgt1XiSK8g+XEhx4i3u6/Wq6diNCDz/cDFQJGmYm5jG6oIeOmCAxV4sda8UIVmHDORVhTPSAWqQWMOTA8a/Q9YfN3Q==\"}');
INSERT INTO `messages_chatmessage` VALUES ('a9f1bfa4ab1442408e86dbde7b5a05ce', 'private', 'f8372daec88d43c8af3e4456180c0fbb', 'text', '7nz7cRfJaMFFJ84+bva1OjnP/g==', '', '', 0, 0, '2026-04-27 22:07:37.717756', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'gKfmSd1n9QkXequUIXOASeqr8kDoAvR+5+Cfngl3/YYM4Vz6Z3R92m1L9otqsmXgNJUOslY25VzPvuJTrJAx3TAesPnXW8oduAIsyPLWDSx1GPe2muqAQHcvqpOkiYZhMCOC0o/9Rh41HiLSgvoundg33qT0saDxeeQuLlExGHHNbgyz7GFCNGr5npnzWFrzuoW07BPIhZHmWKuD/CErnsCeiTqhk/WkVOSoehydm3IC/IZCg4oavtUnxalcMYpkV5YW2ceCQQNHh/2FyX4Wz31JvOTPKPsy6lb8KmowjWodgu4IMhaqlnjW6xhY/kkLlUMj8qbn9hGsCW/e1HdExA==', 'AES-256-GCM', '02s+TDe296Pfx0gX', '{\"5c3c6944-dbcc-45b4-9437-12d83c52f3cd\": \"HyMuzceImW8xSRRbhox5YP9TkmHv36/VtQV9Jz/+9DxXO8OuheRwhb7oLEdQKVTsXGffTIBTP+CaU/067Sq/iKunQPSSwapLWXQJB84KoCnA3UHntj4xKFyNKQb18RT4ezNcWbXY50q+/Vz0XJ/cknLOETDIxq/23VXHIB2AfgcAyHyoZeAa9rLc7nHy+vgBDfT+1PD7qOLIMfuPuuIfYZqOsyefW5M2WbbPxn0HU9tN0p8/OI4FMtyx7J2S8aYy93JbZNNXVX0/oYgV+20XtaIkS8VBo6SKEExB90UUYdBEVRYVF7uvo3jZ2s+l1RpqFfe7Sjl0OiaDpS4I8xdzDQ==\", \"f8372dae-c88d-43c8-af3e-4456180c0fbb\": \"gKfmSd1n9QkXequUIXOASeqr8kDoAvR+5+Cfngl3/YYM4Vz6Z3R92m1L9otqsmXgNJUOslY25VzPvuJTrJAx3TAesPnXW8oduAIsyPLWDSx1GPe2muqAQHcvqpOkiYZhMCOC0o/9Rh41HiLSgvoundg33qT0saDxeeQuLlExGHHNbgyz7GFCNGr5npnzWFrzuoW07BPIhZHmWKuD/CErnsCeiTqhk/WkVOSoehydm3IC/IZCg4oavtUnxalcMYpkV5YW2ceCQQNHh/2FyX4Wz31JvOTPKPsy6lb8KmowjWodgu4IMhaqlnjW6xhY/kkLlUMj8qbn9hGsCW/e1HdExA==\"}');
INSERT INTO `messages_chatmessage` VALUES ('aa251a64cd4f43689f5f4ca2cb320369', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', 'O7vEVoeEFaPiVzbf4matx4PC53vLcA==', '', '', 0, 0, '2026-03-14 02:44:20.290187', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'egLVzQRn5W+BhkR3r5EEkPPystlmHeUH4DTgxhXsp7MYpUAfI7Ed5iCwet1YOzkKeA/RDPW7cAItzSWJZ7HHbPueRhLCFWxf2+s/QBayQncOd0Kvr3+1mpBztgg8a52hK0d/4gPi8ex80urfnstE2UiAnK2p/CHeN95wRJOVjvD2xbEO4KCSmAua2OYj3IaupSqCu/Zc7jjRE5D0MAykSix2b/3Uv5vdR1UWQO27KnD03IkLJPfWQWcp9vHy5XavqxpNYFZcUoE5ShFpt9/VlwxWbKFVby7Z0zSGeot57etrb93uSdBcSU8MHTcLqA6+FkKezMWyoJ77Kl8zClKJLQ==', 'AES-256-GCM', 'sG6lGmwrutF27OZ5', '{}');
INSERT INTO `messages_chatmessage` VALUES ('aca56a84a3bd4567ada86371be4c64c4', 'private', '5d036e9cd05e4b29b86f7b5790d5b721', 'text', 'jYrxIREozAmf1Hed370UEMHu9ByRxg==', '', '', 0, 0, '2026-04-27 19:35:18.947569', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'ZqEMVIX1P1FYGghwkMUT3j7v+K4aGcWmwSbikKbUZ5IhJc8U8ZkbgidjX1hRbA5oyUbB3p+exouPJ7eDWjCrFin0tqJ+zYIgCqVZDHxJdImbyk1KRlu0RDHXnFQpP5ZEqAmqj1zIUTQX/Rm8STBwcbcFWnq5i+KmD6RiPlv+YMIdd6hIOgCh/bvr1lnQPRxt/F34fDZpA3qzrWvV/Ctp93xlLfGcgulx6txOTBOA+KNpQgqz41ew2UwRgsFdp2xzh5w7Y9IqcIG4qCrNs2NjV6B3a9rNBEJtaapsxTZEG/ZyGCvRNPqZdfEatGvPTjVcsO2RGAXhXJY2s2kBKGyxzw==', 'AES-256-GCM', 'rWqZaG86HjctcFcW', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"igkXLvxxhDOSdjBkRyoGe9a9nvRU0v4YvrjeLcnSWUjmno2t8PY6UvX2yDmohNbyzLCwQxjVh95vjgu4GV0gafn3gYxr9Sw/0/sl/Ik7Fnv3bynoDTAzeA8QnCSBqoyDwzd9R0UCNEfSiAh/TEEUMCrWIWQu78OzKtCDsCFyW8X04MQ/ghT+1gEbBCI5/Vq536s3qBWDbndRERbeurl0y5waFi5eRoDOx8DO0pz00FnYKeQyZAul7C0PzvGkgOXxUG3dtz63mMWVtEEKLGKAjSeVivEtjbPYkRbYKBa7JD4R1NaoEm9pT8ZhYZhnrUNu5tXBMHKPLNmUVGpFCKKCRg==\", \"5d036e9c-d05e-4b29-b86f-7b5790d5b721\": \"ZqEMVIX1P1FYGghwkMUT3j7v+K4aGcWmwSbikKbUZ5IhJc8U8ZkbgidjX1hRbA5oyUbB3p+exouPJ7eDWjCrFin0tqJ+zYIgCqVZDHxJdImbyk1KRlu0RDHXnFQpP5ZEqAmqj1zIUTQX/Rm8STBwcbcFWnq5i+KmD6RiPlv+YMIdd6hIOgCh/bvr1lnQPRxt/F34fDZpA3qzrWvV/Ctp93xlLfGcgulx6txOTBOA+KNpQgqz41ew2UwRgsFdp2xzh5w7Y9IqcIG4qCrNs2NjV6B3a9rNBEJtaapsxTZEG/ZyGCvRNPqZdfEatGvPTjVcsO2RGAXhXJY2s2kBKGyxzw==\"}');
INSERT INTO `messages_chatmessage` VALUES ('af3711b9061c46eeba76f9444df72b2d', 'private', 'f8372daec88d43c8af3e4456180c0fbb', 'file', '毕业论文帮助文档.txt', '/media/chat_files/2026/04/27/dcfbffcb-baaa-4b9f-96fe-aedaac377edf.txt', '毕业论文帮助文档.txt', 8456, 0, '2026-04-27 22:07:55.805924', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'Kn8/xAobsuTuM6lL1cpbVIcmypVZrseB6fvPynrVbVwGDL3zQH9qKPUgQQSHfefdIj0zUE31/qU/rWySoUq5ZvKML1um57jXqQ27kH1yD0GryYwhQqFy1zhPlA72zwml4zmVUVe+NKHqcMDiQ5lk8AUnYo62V9+v4uMsffdcH19gd5hu3bpB7n3610dwKo7f40NDXnFrzlJdKLEp3S2bRL0Xw2V8+gKJJSoy0ume3z+7DnoE3n9zYsTH1h5sQvDflDnTk8ogv6fo1Qi2L6GncwKMNpFeVhMiD+zRvMWEljJwz3mDzix2Gdwlir3HpkebUROFVjVpnQfd9LJn/wE+Bg==', 'AES-256-GCM', '1rVQMn1iWu5xV/GY', '{}');
INSERT INTO `messages_chatmessage` VALUES ('c34d9e7f3c774ec8acb5ee21d43962a4', 'private', '07743ec062354897906932ed129783ea', 'text', 'F/9c42rO682sgxtuxp5BZuh1yAqx/6Dx', '', '', 0, 0, '2026-03-25 02:56:22.101565', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'TsvS2hvWEKnpXO0dQ2kHknvSjUo6PzGH3pzufRy/D5WCNn7BbsRRVWfkR02l22W5fKzQIY8wfgu5eU+zE0XBRr87H46FIGQxBGbm4JALrA3eA7ZoIMTe08MzTdYvKfM3QhltEm73ESr4czF1PS7ra9JTAJPZtnqTD2AthmFM3J/hUC9wqC15bUj5Atf+l4RawZsaJJsrIv+s+h0hpCrmt9fIOcsE0UEfpEMGZEbu8SgZ00K1CH8u8hsZ+ZNh4v4JF7hvdQ48Lp+4pUVWmFGI9QWayaExuzwLq/RFD06YRTH9sNRdg6cfmLWjLWZeO9qzj5TMXhpz+sMPGkdxvtfCNQ==', 'AES-256-GCM', 'hWNPTySl9UqVXMVC', '{}');
INSERT INTO `messages_chatmessage` VALUES ('c4f96f69657b4c3abc6d4e923bcf5721', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'text', 'ONt1o75aY7hgx54n9AG9LOLI8BEtkg==', '', '', 0, 0, '2026-03-14 04:06:53.603554', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'CV3uBqMMhvtAcFYZnacUrONqOtsyyW4fGtzYOFRyCCcpgrUGkjt8t+P47nyNWIyXwraGgoGkEYPZK4+S4k32FJAsWun+hPVFjv9zCL8BmnNSC5x1Lpkmy1853xllsRgP7SjNENnPhMQNrursq0U3erjii70rif//cIiiiyHXzqbTMgK13FoVMnHFfqoyCSGyExY6Vun4ojRINJqg2TotP005E1N0ayo+6Bxmv/ZrriChyIO7b6T6ZyKTn6Bdxr1o4QPIxl2PAAhZWjhr9qi1431ugfQqgN/OhN9Gmm5sJprVoHjnrsG9ASAu3NP2TXqBsFKK2CA+U/gWskfQHZVBsw==', 'AES-256-GCM', 'vUdJIaRjBgMMj0AB', '{}');
INSERT INTO `messages_chatmessage` VALUES ('c5f89d2d19fc4e718289bd5519344678', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'CoEZNPddAUDrQBWptO4IMgvN6fLwYA==', '', '', 0, 0, '2026-04-02 11:02:50.516475', 0, 'c2884e1b20454f01a7d8dd48449b411f', 'UgoAOuUBDfulEPGQ8vTXPB4SKuiYodHVE6Kg9fGDqQiPfHiRaQQI3ao8ufqgONDUqzVDWnjfbrOgIdwtRo49XNz8A3/e6oAsX2m9VWpl1uybrjj411KR0suvTyPrumv98qTEKI0S4m6aO4mMuFDrZ+HHGFOcdD5i+0X450zHGiX+Js73M0YKZv1OJeZsd6QJx0nzoeTBQe+bHlvZQ/5ULeIQVma1jTHKQ/HWeXhqo8WYN7+POPedfZxS8uOq2r1tdzvFEwuCQnDBhtFpwBEEmBsBi1l4yAEMv2mDno6jAUX+oM80mlmO6+uLN35JtZc78UhZ8VK506/qRGZEL77few==', 'AES-256-GCM', '8ulsYPudaYoJVSTK', '{}');
INSERT INTO `messages_chatmessage` VALUES ('c7a05f5d023247329f7b9ddee97a5c0d', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', '5q0y13KMaexpLy//aVjHTy0=', '', '', 0, 0, '2026-03-14 02:11:31.660518', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'M/Xu4WMx5+1ve8Dj6p4JP3CX/4RwavQ5galoqobkeO5uoDmQhFQNLd2xI1T2mYElAUn6uucntBY7bOpDGa3k0dtPuDaxsm9xqc2Dg/7TdAYPFI7fB+ifxcFPtWDmEJlf3ITwdUOsCr4hxmrfmC+1gw5NJOxUWMeHxq4F5INvEpew24vlomTZCKKZvk5zoH/ufUtXIQ6uAf2wtVNKIRphnhCojfZmekrigKX9MiC8+sykry8R5Y0OKxEIx0znwHV2syC771mA7JuRpzXYoayKBAx2o9R/voZ48wqBU0CG1C5nt+OR92FcfsWnHFU+BYVbcgedS/av76m0vkJKpDjChA==', 'AES-256-GCM', 'QiYPepcBwL/YNKEd', '{}');
INSERT INTO `messages_chatmessage` VALUES ('c81504c6e92f48f18f8fd422a31530c7', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'text', 'xnpMI3qGx/Cn9Nwavk0qUsY=', '', '', 0, 0, '2026-03-14 02:08:54.959282', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'TdSd+6QUbsEYE4z5COJS9JlnGsZ3SgyUB089gx2SGlZnMe3g805YXEFAjb0uvXYs2pPvjnGzt50n2yGKMHC1UjZJfw3wKexu+Cs2o+C+5WldQ1V9Z9Ol09pOdaqSyy9w0JskByDknjJaJ8beWaMfOuJDtvQmXoJSBTuhJyjR1LKr/TrxDwr+XyEdYIN7SJyO8DJTo0mxLYunAeIBbCk71KJ9unswhXs6JiSjmevmBeWEr7p7Rbm+T/5BC+egAPLyfr46rob0+Emcm8+oL7grgsQoCqnVTt1AEfOfc2/HKK7xcQhVOLCunGMveN1WPItoKA08ps5ApZREl6xhndl7sA==', 'AES-256-GCM', 'yaFv7KfCNyxV1UV2', '{}');
INSERT INTO `messages_chatmessage` VALUES ('cd25b373d4c6441780adf62dfa33078a', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'text', 'nWIQzMuZiM/LR279QpinK6e2bwY=', '', '', 0, 0, '2026-03-14 02:09:01.441115', 0, '5c3c6944dbcc45b4943712d83c52f3cd', 'ixGpFvGmNOGbIMpUh4CO6WpW/FRAngDfalFvsMokmy7PLYbdHkTnIz992RkngZRHOHLpQI8de8lLm0orjPtizVNhpOtnDIX8lA0DQukEyOmVLghPAUn6zzuyY73rz5MsqRfF2GOm+GC7kvWGx+BnrBk7lNPGqDRCHoW2fJMFW0ztDiL/vZ6bBva8GkMDvwKIYaiyAdo8vyfLK5TwTQL6LaWUd6+mb6DGorE33ebtHxuyEN7kX4LQMNJT0oCDqNppc91+QqewFIUSO8GcIlVp6k5Q5MZdAL5njy8QKQkg4vIxoIaHCDc5b+4PFSkxhHZj9gzE3z9beGvz6zLkHcXKSg==', 'AES-256-GCM', 'jXfwymmADafeyNKA', '{}');
INSERT INTO `messages_chatmessage` VALUES ('d098d60edd7c4a9997bf78923eef484f', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'file', 'requirements.txt', '/media/chat_files/2026/03/14/389acea9-88ec-4af3-aba9-ad621f823914.txt', 'requirements.txt', 123, 0, '2026-03-14 02:45:07.964952', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('da284460308b47f2bca7aa392ba65850', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'file', '001.jpg', '/media/chat_files/2026/03/14/d4ce477f-601e-42db-8061-d0db706898eb.jpg', '001.jpg', 437311, 0, '2026-03-14 02:45:31.861708', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('da777b73ca924c6db15e3aedb067555a', 'group', '1f40df22d7d3419988a005890dfc1b91', 'text', 'WpOLrS+owsgR72TcD/o2kdmBLVw9Pg==', '', '', 0, 0, '2026-04-02 10:09:27.014288', 0, 'c2884e1b20454f01a7d8dd48449b411f', '', 'AES-256-GCM', 'M40cUOs1vmUzma8x', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"V3qHtcIBTbN9tyr0blhL0DCa7bzofHx+4ATmg1ErlyiQnR0nhcpBOL0ebvDXBvVBKRsZjWaThn7b+pSBypSPtmQGvV+q8bYTZI70GSy9f/tJNqBpH9OAA4COMrQ1Bcbwff6i4IkNzPPDtidDiuoQKnUG4Hf4Pjw3T3FD64wYMtdRmlT+i8aQspyDToa7O+23A5Wpa0zaIZuo7KpvHQGem8n+VEdCVxktKCCAOXZo06ybrwInt8k5ctbUZjgJl477YHP8brgtJo2YCxTOQfEaBa2jp+MbNtse5OG8Nq8nt3VMls/JqPPwXFIjZXdSjvNJlRUUIlxgZNIgvsVJBuKjXg==\", \"c2884e1b-2045-4f01-a7d8-dd48449b411f\": \"KbVifnT9b0qSgRacYGXLzla9HkkA6OYpNioIvGBlc9Kj2Ztb2u43FmP6dj66rAISkGUNX6iJdLxa0r8CVAaEE650344um+kZwjEVklDk1RUa/Xj7AsMMwJ/iTEV4n8jOcMmD2jB3OreARVxdB73gi0NbuyNJYsT8mnoaLmDrFhNmn5KcvaxsgnPsQHnXuln/9qKS051c64TvCueMGHJKaji5DSH1KWyHpu60vBrWdQoIV+y9ojnsQaxC9TV+uP/u5AzHqVj5xf4g78KCIDA551fGEUodZZbnlQhF1op67JxS+RJ4PMNUstlj0ohvlvmZfqLelAIcBnibmGfidXegfA==\"}');
INSERT INTO `messages_chatmessage` VALUES ('dc7f898a88854f6f8a594b4f626988dd', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'text', 'n24gOJHEyTLGR0IAC5EwMdieRQIoBA==', '', '', 0, 0, '2026-04-02 09:22:16.791327', 0, 'c2884e1b20454f01a7d8dd48449b411f', 'Co6DdkDiWNPhFio8/3EMh2xklI0Z2HOrWwzHG38c8otF82B84VVRi7F3kzX4GoMhuBBnHS9yWqsfbOo7+LaBXVwFd43FumnFp2CKrG+623PiPpf9iX1ephgCJvxDd8jtpMeDnGRapT+68BrD0Qzoba47joGubqi8/D+m2Y0ErnlxowAkP4KkBU7B6F4S+WhzAT1TvgZNTjhX7B3xJ+Qnpq5IwTg5AGVNe3iad6hOOTI+CtzojAAoPaUNS2GEKZpjiGw3nCZrZKEqleJvj6fKKHGnIQ+pU8Umuh0aRACvXryTZR9aDald8+TD2GUGoMimPDYsPDJassYlj+nnC4jong==', 'AES-256-GCM', 'STV2BbNt0Eh7AMrc', '{}');
INSERT INTO `messages_chatmessage` VALUES ('de560966166d454195a0653103997748', 'private', '0d76f6f4282e44ee8385fc1228f980e1', 'text', 'ruklacFiSUc/5FbQ9f2n4k5mqQ==', '', '', 0, 0, '2026-03-07 07:19:15.921265', 0, '07743ec062354897906932ed129783ea', 'jBSZ8WLiMybcVDFdy0Et5CSfOIosi6qmVBLIP7smqlndlb+e85sL1G+TFZpJRPwic803RmOocl3KVKI1mPGHyTzZqZ1OIxTw1cBPFHp/WU6O39JrMfkaZUo3jNekDaut4Uad35mxz5yPweV5JyXHF811gDYlbYKpHsYNs37UBScZNCTmn2S7x7zsAzPr5rSwa/wgZEwkS2uECIrfJgsiFSz3w0AC7jHIZnBl6OkefN0azyvnTmOm9h9vlKV+Yj3e4Hd7RAY9lFaMmw8rvztmRpnDfE82i/Hrn+DmueJ5Vm7l6mYCDIBGhV0KuY4Mi8lpYWNjY3vyUCUU0zhudR3jkA==', 'AES-256-GCM', 'H/w4RI6OC17HazrC', '{}');
INSERT INTO `messages_chatmessage` VALUES ('e77f304af8c842aeaee0d9f634692b08', 'private', 'c2884e1b20454f01a7d8dd48449b411f', 'file', '001.jpg', '/media/chat_files/2026/04/02/6c64310c-af03-4a50-8b34-d26e742dde7a.jpg', '001.jpg', 437327, 0, '2026-04-02 11:02:06.226351', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', 'hKRGQsXVr2D+1248ufrnC0CNk6mwIhuSrgrR5A7x4ZEinU9UF/hDfmUNLNR9YrIz0Sfdv4DfBC7F6kjJQQjoNyBzWq1BLyoZWHKewpeuaN59d0m0tXRgU4lVrcJdYSADUtWYwCVfoUzg6dyBZwn/yIG8Lomx5Rs63l1bawtbifPowi+x8gfR7CwrEJTR/ou98Egu3slTV/n2fp7t6izo0yIsGF+BwGNjog2Hxpk77p2R9U6uNC++jGIrb16cL1xpCrjvC07asAfLmGD2x5FYDaPpA27NigYXWYZNSiiJxhbLY513ULA1bXNMUVqHD43ksySEV6XN/OIQI61lMDJg4w==', 'AES-256-GCM', '1nQqmFueyf6MKqXw', '{}');
INSERT INTO `messages_chatmessage` VALUES ('ed0c6d41d84c4241b93d0fed9319cb23', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'file', '001.jpg', '/media/chat_files/2026/03/14/67a274d7-1fc5-4002-a99c-47b6424bbd8a.jpg', '001.jpg', 437311, 0, '2026-03-14 02:11:46.857191', 0, '5c3c6944dbcc45b4943712d83c52f3cd', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('f1fe97e41be84c408b0b8e1d209d2294', 'group', '1f40df22d7d3419988a005890dfc1b91', 'text', 'sJuKq9UumVYCzeMFfR+UQxGURP6QYQ==', '', '', 0, 0, '2026-04-02 10:09:53.954041', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', '', 'AES-256-GCM', '9FjIw9GAtOw/2Am+', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"aevH+spFGIwjFJ2TAW/aXAqLNFDB1JP1tcyowrtMVlf/E/1tfVxSfRORtBQRhp1SrCGHUodxxa8GAPzMpUYB1GjfFvYUrA5wr+5xHkasUc/g0axBQkMu9utBc7ShrW+AY9eCwq5P0AK5bpJUFiVWtKj6HzHXDYvgDtiylIZxqRpoBWDoFOzwHChAPjw5paLnKNUJL7r7iH2+8a0q9TzVn/dBsqgCB0py5s6rPSRC+mw9jFvPBodqzApDVHqkIdNeL9pFbOdLrvun31Nzk9mLq+xpa/fr0TAyuIeplTLxzeLLOMJ4Oh1hLXrUZPJl0JzNjCj1Oo1H/JCCF+zLSth6nw==\", \"c2884e1b-2045-4f01-a7d8-dd48449b411f\": \"n4xAc5H408ZluSC68iL+FccPAm71yTeiO59u4KtQD8jZyjkEDkfcHoWK67yHKln7mH34Sg40ryPQNbhrZZKeX600ktYbHUD8ReL9On/OUwBH1zU2jj4jwuIdkz5J+vPp46LxWpOCyesBCJxiTWdrPras3CO21IUifJJs2egsg0Yu8uHdkHCzssfUuNTHI1taT7v5ADKH7/GDar75BOaZQ6sTSQk3/yG5ubvCmPR3f1pkvlRr3M61Ge7pM2H788yj/lGNs4pSUJYhKD4wfWe6SvbrdNADs8TV0v7rnfXkW75wQjuTz/Womt9Qn1Xm8/6OlPkM2csMu+WAldLGb6CAFg==\"}');
INSERT INTO `messages_chatmessage` VALUES ('f3ad8ac130c6443397b715373f069fc8', 'private', '5c3c6944dbcc45b4943712d83c52f3cd', 'file', 'requirements.txt', '/media/chat_files/2026/03/14/33c9ccf4-a0ec-4c0e-8367-84dead838e66.txt', 'requirements.txt', 123, 0, '2026-03-14 03:18:48.747856', 0, '53531daf69dc4d53ba9783ea3b7bbd1a', '', 'AES-256-GCM', '', '{}');
INSERT INTO `messages_chatmessage` VALUES ('f8b1abfe0e774960be79d4f8d417cbd9', 'group', '1f40df22d7d3419988a005890dfc1b91', 'text', 'AWDggAu4GXXBqtzXZQizGsbusiLOoA==', '', '', 0, 0, '2026-04-02 10:09:48.046558', 0, 'c2884e1b20454f01a7d8dd48449b411f', '', 'AES-256-GCM', 'MG9E0HX1PkI911kU', '{\"53531daf-69dc-4d53-ba97-83ea3b7bbd1a\": \"DAZW9hNQY+SIqQUr5AO0nhpvcxh44xG/RYZtMrjPwUE4a3+kvUybhD22jYkhACGgtbhz5ckz+/WrcbFbGFTUv6KMVE9CNpgWJyS5Zeb2El1Sq2/Y8NXD0IE8HtQhinSnGXwEX7i+8x/2JsYYjVP6rgJYQ4v8T73YVrXg2RjFK7ZbcMHYEp8WuoJwJrQ/tk7eZ3LZTd6xM0QNXsBGPeWwOmYKglv6ms2lRVENGH0SaKGweH33no3+1Js35KVE0YzmpVcSotW9cTHNvy1FznCUG4ObzhyYf0K3sZ1C5grw01e6CvBEfK5ID6H+e5+wTpoZajJFEZwni/Js5eaEA84rOg==\", \"c2884e1b-2045-4f01-a7d8-dd48449b411f\": \"MlJ8sHYIvrRJmZ8MJGenApeqz7BPMe2Xb4rO4Gn9uNLzrWWlhLxJyIL4DbmeoR6Bzrirj1ItGG63+f+LkeQUp10bwcNLE74TW6IlsoNd/b5UiTJVQW9wJQUsRBZAplVo4/6BuwsvUDMzy48H7HNYl+7Jn6i1buvfwMumTS3hxTvH9gVX1+8NKs4n999DlQKC1onv5lg8lxuKmtPbIYMv754TVqHpAHus1SnJerrhCW5FimDddpZea8gfs6j7Omd8wNj0aHj0+RfZGdiB62cciKl0SCzB2NcIHilnRyeKtP+g9/TP3wxxDM8IllGzn1lutesyEeBl8tw2SCMY+S6Tog==\"}');
INSERT INTO `messages_chatmessage` VALUES ('fb85b6b93d6048dd831eda9b92a31778', 'private', '53531daf69dc4d53ba9783ea3b7bbd1a', 'file', '5a631a9b2d3eef0322a759c99d5d27ac.png', '/media/chat_files/2026/03/14/ade92c2a-2e78-4fc7-9544-add23bf5ecdb.png', '5a631a9b2d3eef0322a759c99d5d27ac.png', 4542296, 0, '2026-03-14 02:12:37.866721', 0, '5c3c6944dbcc45b4943712d83c52f3cd', '', 'AES-256-GCM', '', '{}');

-- ----------------------------
-- Table structure for token_blacklist_blacklistedtoken
-- ----------------------------
DROP TABLE IF EXISTS `token_blacklist_blacklistedtoken`;
CREATE TABLE `token_blacklist_blacklistedtoken`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `blacklisted_at` datetime(6) NOT NULL,
  `token_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `token_id`(`token_id` ASC) USING BTREE,
  CONSTRAINT `token_blacklist_blacklistedtoken_token_id_3cc7fe56_fk` FOREIGN KEY (`token_id`) REFERENCES `token_blacklist_outstandingtoken` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of token_blacklist_blacklistedtoken
-- ----------------------------
INSERT INTO `token_blacklist_blacklistedtoken` VALUES (1, '2026-04-14 13:48:44.052924', 1);
INSERT INTO `token_blacklist_blacklistedtoken` VALUES (2, '2026-04-27 20:49:48.992393', 17);
INSERT INTO `token_blacklist_blacklistedtoken` VALUES (3, '2026-04-27 21:01:51.106368', 18);
INSERT INTO `token_blacklist_blacklistedtoken` VALUES (4, '2026-04-27 21:25:49.076485', 26);

-- ----------------------------
-- Table structure for token_blacklist_outstandingtoken
-- ----------------------------
DROP TABLE IF EXISTS `token_blacklist_outstandingtoken`;
CREATE TABLE `token_blacklist_outstandingtoken`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `token` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `created_at` datetime(6) NULL DEFAULT NULL,
  `expires_at` datetime(6) NOT NULL,
  `user_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `jti` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `token_blacklist_outstandingtoken_jti_hex_d9bdf6f7_uniq`(`jti` ASC) USING BTREE,
  INDEX `token_blacklist_outs_user_id_83bc629a_fk_users_use`(`user_id` ASC) USING BTREE,
  CONSTRAINT `token_blacklist_outs_user_id_83bc629a_fk_users_use` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 38 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of token_blacklist_outstandingtoken
-- ----------------------------
INSERT INTO `token_blacklist_outstandingtoken` VALUES (1, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Njc1MDIzMCwiaWF0IjoxNzc2MTQ1NDMwLCJqdGkiOiI2OWJkMjBhZmVlNDQ0YWNmODdhN2M1YTEwMDgzMWQ3ZSIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.Fqd0FwCZ6Yr5aYhzefA0x84g3IYc1sExrPdlhB1W7jo', '2026-04-14 05:43:50.783228', '2026-04-21 05:43:50.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '69bd20afee444acf87a7c5a100831d7e');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (2, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Njc1MDUyNCwiaWF0IjoxNzc2MTQ1NzI0LCJqdGkiOiI5OGIyMjBiOTIxNzY0NjJhYjljYjhkMGI2OWVhMzYyYiIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.ke_69zBKxJRrpOfJyqOj2zjvMuPEbPTeVRdDxbgi3jg', '2026-04-14 05:48:44.021656', '2026-04-21 05:48:44.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '98b220b92176462ab9cb8d0b69ea362b');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (3, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Njc1MDg0OSwiaWF0IjoxNzc2MTQ2MDQ5LCJqdGkiOiIwZjliMjhjZTUwNTI0ZDUxYTk0MjNhN2JkMmEwZTM0ZCIsInVzZXJfaWQiOiI1ODZmNWU3MC04OWI3LTQzODgtODZmZC0xMzg2NDBhNGJkMDAifQ.-kLO03k5A9BB9GKKJHf0X_kxGouho6UEvj2a3TrDhls', '2026-04-14 05:54:09.849861', '2026-04-21 05:54:09.000000', '586f5e7089b7438886fd138640a4bd00', '0f9b28ce50524d51a9423a7bd2a0e34d');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (4, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4Mjg3NCwiaWF0IjoxNzc3Mjc4MDc0LCJqdGkiOiIxYTg4MmU5Mjc3YzY0Yzg2YTFhY2Q1OWRmMGIwN2EwNiIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.KrEE9cJCzSigyIiynsvC9RAq2SnzBb2C3zBYEIn2xOI', '2026-04-27 08:21:14.993674', '2026-05-04 08:21:14.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '1a882e9277c64c86a1acd59df0b07a06');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (5, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4MzExMSwiaWF0IjoxNzc3Mjc4MzExLCJqdGkiOiI0ODBiNzdmNGRlNTg0YWZjOGYyZDlhOTE2NTUwNDMwNyIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.9-1-8I9F1uN1g8c6AAoxhmubNYI4vrRp8b4OgbkpjGs', '2026-04-27 08:25:11.785050', '2026-05-04 08:25:11.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '480b77f4de584afc8f2d9a9165504307');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (6, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4MzE1OCwiaWF0IjoxNzc3Mjc4MzU4LCJqdGkiOiIxYjQ1MmQ1YzU1NzY0NjU3OTU5OThjODI0NDZkZDE2NCIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.KtQM2mqUGQ1Dpyn6hPyjThFFR0OOvqNAo7hkqwhjSU4', '2026-04-27 08:25:58.230248', '2026-05-04 08:25:58.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '1b452d5c5576465795998c82446dd164');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (7, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4MzYyNywiaWF0IjoxNzc3Mjc4ODI3LCJqdGkiOiI1MmExNjViOTBiMDI0MWMxOTJjZTcwMzk3OTQ4MTdjNiIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.DWCF1fcI29B_631XYKEtjzfp1mJ0Myh-THWWIm9XoIU', '2026-04-27 08:33:47.015996', '2026-05-04 08:33:47.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '52a165b90b0241c192ce7039794817c6');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (8, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4Mzc0NiwiaWF0IjoxNzc3Mjc4OTQ2LCJqdGkiOiIyYmFlYTljMmRiZWY0MGE2YjBkNDI2NTRlMWY4YWExNSIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.iFRBNt_-74il-18i4LEayrJ-D8lkzCRF3h0HnzGdZo4', '2026-04-27 08:35:46.285272', '2026-05-04 08:35:46.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '2baea9c2dbef40a6b0d42654e1f8aa15');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (9, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4MzkxMiwiaWF0IjoxNzc3Mjc5MTEyLCJqdGkiOiIwZmJmNjYxMGI4MzU0YTI0YWMwYWIzNmQxOWVhMWQzMCIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.VS_PRMs0eqp0WUKYw1OQpcdR9NVrbihhGr6cgxeIuz4', '2026-04-27 08:38:32.916788', '2026-05-04 08:38:32.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '0fbf6610b8354a24ac0ab36d19ea1d30');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (10, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4Mzk4NywiaWF0IjoxNzc3Mjc5MTg3LCJqdGkiOiI1Y2JkOWM3ZTEzYzA0Mjk5OWE2YjI0ZWYzZjZlN2M2YSIsInVzZXJfaWQiOiIzZTY3OWRkYS0xZTQyLTQwMjQtYjBkNi0zMjRjNDg5MTY3ZjYifQ.MwbeTrzSrwNrhYHAxKpb8KRcGu71gk_WxU7HqyM-kZY', '2026-04-27 08:39:47.921685', '2026-05-04 08:39:47.000000', '3e679dda1e424024b0d6324c489167f6', '5cbd9c7e13c042999a6b24ef3f6e7c6a');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (11, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg4NDUwMSwiaWF0IjoxNzc3Mjc5NzAxLCJqdGkiOiI3OWUzMmY2YzNjOGE0MGY2YTYwNmYzN2Y1ZDIyNjliNiIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.djFYGo6iU4HR6SXGtG-okp4OJ51V_MUvsolsTMXsul8', '2026-04-27 08:48:21.501730', '2026-05-04 08:48:21.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '79e32f6c3c8a40f6a606f37f5d2269b6');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (12, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5NDQzNiwiaWF0IjoxNzc3Mjg5NjM2LCJqdGkiOiJlYmU1MTY3OGZjNDY0YjMxOTAyZGExZDUyZDY5MmNjZSIsInVzZXJfaWQiOiI1ZDAzNmU5Yy1kMDVlLTRiMjktYjg2Zi03YjU3OTBkNWI3MjEifQ.rrpRX2P3AOksjqfiT641f4L0Pz4JTIDtdPHG8Wvc6H8', '2026-04-27 11:33:56.618917', '2026-05-04 11:33:56.000000', '5d036e9cd05e4b29b86f7b5790d5b721', 'ebe51678fc464b31902da1d52d692cce');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (13, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5NDQ0MywiaWF0IjoxNzc3Mjg5NjQzLCJqdGkiOiJhMGQyNzgzMzc3ODg0OTY2OTVkYThlMGYwYTJlYTMyYiIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.fhp-HyunxtKeW7ImX0pNwV7l5b3HQ-dhhLmS5TjSnXM', '2026-04-27 11:34:03.385246', '2026-05-04 11:34:03.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', 'a0d278337788496695da8e0f0a2ea32b');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (14, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5NDQ5MSwiaWF0IjoxNzc3Mjg5NjkxLCJqdGkiOiIxMDc1YTYwMjAyMmY0NTA1OTFmZWJlZmU0ZWJkZWE2YiIsInVzZXJfaWQiOiI1ZDAzNmU5Yy1kMDVlLTRiMjktYjg2Zi03YjU3OTBkNWI3MjEifQ.tFVFQtLUPWHhS6s3C8XNIZ2vlFL8JjwOrz9_1R9cP3s', '2026-04-27 11:34:51.283210', '2026-05-04 11:34:51.000000', '5d036e9cd05e4b29b86f7b5790d5b721', '1075a602022f450591febefe4ebdea6b');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (15, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5ODA0OSwiaWF0IjoxNzc3MjkzMjQ5LCJqdGkiOiJiZWQyMTg5MzNjMDk0ZWIwOTQ4YjYxMWNmMDU3YTY4YiIsInVzZXJfaWQiOiIzMGIzMTUzMy02NzdkLTQ3YzMtOWYzMC0wZDIyZDBiMjkwYzcifQ.xcyw84HTVmimApw9B41iNgk9eIgEbUanG_BC8P7K_30', '2026-04-27 12:34:09.327595', '2026-05-04 12:34:09.000000', '30b31533677d47c39f300d22d0b290c7', 'bed218933c094eb0948b611cf057a68b');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (16, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5ODA1NywiaWF0IjoxNzc3MjkzMjU3LCJqdGkiOiJmNWVlMDYwMmU1ZTU0NWI3ODI1OGY0ZmNiNjZjYmFmYyIsInVzZXJfaWQiOiIzMGIzMTUzMy02NzdkLTQ3YzMtOWYzMC0wZDIyZDBiMjkwYzcifQ.bVJsIS0_BrO0d5oK9CQQ69n04GIxdEHZkoYuKLPPd3g', '2026-04-27 12:34:17.977596', '2026-05-04 12:34:17.000000', '30b31533677d47c39f300d22d0b290c7', 'f5ee0602e5e545b78258f4fcb66cbafc');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (17, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5ODA4OCwiaWF0IjoxNzc3MjkzMjg4LCJqdGkiOiI4Y2ViM2M5MGY3Yzg0NjUxOGYyMDk5NDgxZDUxZGU3ZSIsInVzZXJfaWQiOiI1ZDAzNmU5Yy1kMDVlLTRiMjktYjg2Zi03YjU3OTBkNWI3MjEifQ.qY1yWryGEw4Sl4v6RgFLqSmx7bC_nFP0KKI9lb4Un0c', '2026-04-27 12:34:48.903618', '2026-05-04 12:34:48.000000', '5d036e9cd05e4b29b86f7b5790d5b721', '8ceb3c90f7c846518f2099481d51de7e');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (18, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5ODgxMSwiaWF0IjoxNzc3Mjk0MDExLCJqdGkiOiI2OGIzNDYzYmE3NzA0ODFkYTUzOGJhMzY1Y2Q2NjAzNyIsInVzZXJfaWQiOiI1ZDAzNmU5Yy1kMDVlLTRiMjktYjg2Zi03YjU3OTBkNWI3MjEifQ.7t2jNLITCX_dH0708lqPfGruVeU0up6Y9g5WCy5WHmw', '2026-04-27 12:46:51.014703', '2026-05-04 12:46:51.000000', '5d036e9cd05e4b29b86f7b5790d5b721', '68b3463ba770481da538ba365cd66037');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (19, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5ODkyMCwiaWF0IjoxNzc3Mjk0MTIwLCJqdGkiOiJkYmYzMjJmZjE2MmQ0N2Q1YTUwM2RjNjE5OTIxMDZjZSIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.hbgEE40d1POCtiRDuVA2euXKhQM0j3SKVWwXmDTNB14', '2026-04-27 12:48:40.110451', '2026-05-04 12:48:40.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', 'dbf322ff162d47d5a503dc61992106ce');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (20, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5ODk4OCwiaWF0IjoxNzc3Mjk0MTg4LCJqdGkiOiJlOTFhNDI0MDI3MDI0ZmE1ODJjNTg2NWI3ODc5ZjMzNSIsInVzZXJfaWQiOiI1ZDAzNmU5Yy1kMDVlLTRiMjktYjg2Zi03YjU3OTBkNWI3MjEifQ.x80h92sPQafGRpLbvO2VgrD91g6j0zeC0FyDWNaqzew', '2026-04-27 12:49:48.979376', '2026-05-04 12:49:48.000000', '5d036e9cd05e4b29b86f7b5790d5b721', 'e91a424027024fa582c5865b7879f335');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (21, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5OTcxMSwiaWF0IjoxNzc3Mjk0OTExLCJqdGkiOiI0NDM4NTA4MDAyODE0NjBkOTkzNjk5YTVhMDgzM2MwZCIsInVzZXJfaWQiOiI1ZDAzNmU5Yy1kMDVlLTRiMjktYjg2Zi03YjU3OTBkNWI3MjEifQ.tE2hc46wtHijLHavTQsscYFVzlXY3N9kTm1yA0aGoH0', '2026-04-27 13:01:51.079408', '2026-05-04 13:01:51.000000', '5d036e9cd05e4b29b86f7b5790d5b721', '443850800281460d993699a5a0833c0d');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (22, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5OTg3NSwiaWF0IjoxNzc3Mjk1MDc1LCJqdGkiOiI4MDIzN2Q5ZDM0MTk0ZjJkOTVmMjU0ZjE4M2I1Yzg1ZCIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.CD8anIQ0FxuP8HrRMAbE_AWVK0_wObo7aYqLcR3yqNM', '2026-04-27 13:04:35.980867', '2026-05-04 13:04:35.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '80237d9d34194f2d95f254f183b5c85d');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (23, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3Nzg5OTkwMywiaWF0IjoxNzc3Mjk1MTAzLCJqdGkiOiI4YWY2ZTY4Y2ExNjY0MjAwOTVlMmM5OWNlZGI0NzcxMSIsInVzZXJfaWQiOiIzMGIzMTUzMy02NzdkLTQ3YzMtOWYzMC0wZDIyZDBiMjkwYzcifQ.CHymjwO35yu9kOzjXCRc1zcUS7xD4SWxFqpB9L-WJGI', '2026-04-27 13:05:03.444958', '2026-05-04 13:05:03.000000', '30b31533677d47c39f300d22d0b290c7', '8af6e68ca166420095e2c99cedb47711');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (24, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMDAwMiwiaWF0IjoxNzc3Mjk1MjAyLCJqdGkiOiIyMzFlNDQ5NDhhMGQ0NWFiOTE4YjU4MWUwZDEzMDQ3NSIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.8u7oSxA7NLYEwdhfL2ifgLdawP6V6Dx6798mnML33m4', '2026-04-27 13:06:42.452551', '2026-05-04 13:06:42.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '231e44948a0d45ab918b581e0d130475');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (25, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMDIzMywiaWF0IjoxNzc3Mjk1NDMzLCJqdGkiOiJmZWUyM2M1ZmU4M2Y0NjExYTM0YjA2NWJkMzljYWU2NyIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.G_zfg7vk00txQ6MgAznoGoA9tGzUA7IA8TXlRKDVQNM', '2026-04-27 13:10:33.072174', '2026-05-04 13:10:33.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', 'fee23c5fe83f4611a34b065bd39cae67');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (26, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMDI0OSwiaWF0IjoxNzc3Mjk1NDQ5LCJqdGkiOiI0MDE5OGYzOGY0ZTM0MmVjOWIwNDc1ZjAwYjIyY2RmNSIsInVzZXJfaWQiOiIzMGIzMTUzMy02NzdkLTQ3YzMtOWYzMC0wZDIyZDBiMjkwYzcifQ.0fAR1H6hBCLAvP_i27CnORwkREaX0aYkicDK6V6bAJE', '2026-04-27 13:10:49.014786', '2026-05-04 13:10:49.000000', '30b31533677d47c39f300d22d0b290c7', '40198f38f4e342ec9b0475f00b22cdf5');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (27, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMDI2NiwiaWF0IjoxNzc3Mjk1NDY2LCJqdGkiOiJmODUwM2E1YmExOTc0NTg1YWFkNWUyN2ZjOTY2ZGQwOSIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.eGZzPETC_Fakm6V2WxuqP_yEM_Jov6PaLGtEnIMZOmM', '2026-04-27 13:11:06.497923', '2026-05-04 13:11:06.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', 'f8503a5ba1974585aad5e27fc966dd09');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (28, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMTE0OSwiaWF0IjoxNzc3Mjk2MzQ5LCJqdGkiOiJkZWU4NTk5MWE5ZmU0MzBhYmM4ZjljNjk3MGI3YTAyNyIsInVzZXJfaWQiOiIzMGIzMTUzMy02NzdkLTQ3YzMtOWYzMC0wZDIyZDBiMjkwYzcifQ.Hy_eKBvPEXZf3mbFUJ5OpQHv6cxX3P8C5W3OZSVrbIU', '2026-04-27 13:25:49.071488', '2026-05-04 13:25:49.000000', '30b31533677d47c39f300d22d0b290c7', 'dee85991a9fe430abc8f9c6970b7a027');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (29, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMjAzMCwiaWF0IjoxNzc3Mjk3MjMwLCJqdGkiOiIyZjg3YjAwMzk2ZWE0NzZmYjBlZDg2MzZiYjk2NTQyNyIsInVzZXJfaWQiOiI1YzNjNjk0NC1kYmNjLTQ1YjQtOTQzNy0xMmQ4M2M1MmYzY2QifQ._3-rSRs5CHRmmuefCd5L8dVA9Iqey9j9U46N8N_3aO0', '2026-04-27 13:40:30.530024', '2026-05-04 13:40:30.000000', '5c3c6944dbcc45b4943712d83c52f3cd', '2f87b00396ea476fb0ed8636bb965427');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (30, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMjA2MiwiaWF0IjoxNzc3Mjk3MjYyLCJqdGkiOiI1YWY4MzY0ZDI3OGQ0MzQyYWVmMzU1ZTc1YzY1MjhkNCIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.S4cMLzoSwi3BETzCsA3uaE4JzmpB-kI0Hzo4I_jNOE4', '2026-04-27 13:41:02.676095', '2026-05-04 13:41:02.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '5af8364d278d4342aef355e75c6528d4');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (31, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMjE5NiwiaWF0IjoxNzc3Mjk3Mzk2LCJqdGkiOiIzMjliOTAxZmJmZTc0NTdkYjA1ZTgyMzE5NGJkMjU1MyIsInVzZXJfaWQiOiI1MzUzMWRhZi02OWRjLTRkNTMtYmE5Ny04M2VhM2I3YmJkMWEifQ.qtiuSFMk-ZvBdAHteuNO6C1_kp0C-UuBie5X-CNSZrg', '2026-04-27 13:43:16.532108', '2026-05-04 13:43:16.000000', '53531daf69dc4d53ba9783ea3b7bbd1a', '329b901fbfe7457db05e823194bd2553');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (32, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMjIwOCwiaWF0IjoxNzc3Mjk3NDA4LCJqdGkiOiIzZDBmMzY5NjhlYTg0MzZiOWQ0NTc0MTkxMDU0YjgzMyIsInVzZXJfaWQiOiI1YzNjNjk0NC1kYmNjLTQ1YjQtOTQzNy0xMmQ4M2M1MmYzY2QifQ.Com9BLIqgBzb5amhYosdSoK8op779dxuxsQPVDk7ovk', '2026-04-27 13:43:28.379125', '2026-05-04 13:43:28.000000', '5c3c6944dbcc45b4943712d83c52f3cd', '3d0f36968ea8436b9d4574191054b833');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (33, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMzU5MCwiaWF0IjoxNzc3Mjk4NzkwLCJqdGkiOiI2ODhmMzQ4NTU5MWM0ZmNkOTJmNDgzZjBlYTVkMTE1NCIsInVzZXJfaWQiOiJmODM3MmRhZS1jODhkLTQzYzgtYWYzZS00NDU2MTgwYzBmYmIifQ.MX9SluimMHZAeshP2fUTEntV3UCEwIR53vqBAeZcaWo', '2026-04-27 14:06:30.290423', '2026-05-04 14:06:30.000000', 'f8372daec88d43c8af3e4456180c0fbb', '688f3485591c4fcd92f483f0ea5d1154');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (34, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMzU5OCwiaWF0IjoxNzc3Mjk4Nzk4LCJqdGkiOiJlODE5YTMxYTY5YzI0NWMyYjg2NDA5MzQzMGNmOTIxMyIsInVzZXJfaWQiOiJmODM3MmRhZS1jODhkLTQzYzgtYWYzZS00NDU2MTgwYzBmYmIifQ.D8vWGdVRfVz9rBxlTt8q1Yo_mr0QDyU4Y2V8Yyqg5r4', '2026-04-27 14:06:38.562229', '2026-05-04 14:06:38.000000', 'f8372daec88d43c8af3e4456180c0fbb', 'e819a31a69c245c2b864093430cf9213');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (35, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMzYzNCwiaWF0IjoxNzc3Mjk4ODM0LCJqdGkiOiI4OWIzMDdjNzZjNmI0NmRiYmNmZTIwNzVmNzRjMWFjMCIsInVzZXJfaWQiOiI1YzNjNjk0NC1kYmNjLTQ1YjQtOTQzNy0xMmQ4M2M1MmYzY2QifQ.JVRwNkfASSztkVSe_M2joiebuzopASh7_K21ol6koQo', '2026-04-27 14:07:14.520314', '2026-05-04 14:07:14.000000', '5c3c6944dbcc45b4943712d83c52f3cd', '89b307c76c6b46dbbcfe2075f74c1ac0');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (36, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwMzk2MywiaWF0IjoxNzc3Mjk5MTYzLCJqdGkiOiJhMTY1YTNiODQwNjU0ZmY5ODJjOTA4NzFlZGFkZWI0YiIsInVzZXJfaWQiOiI1YzNjNjk0NC1kYmNjLTQ1YjQtOTQzNy0xMmQ4M2M1MmYzY2QifQ.GhxoCavCOc_SWZa7Lj64sbYBxW49Zou3mzteJ9q9aEk', '2026-04-27 14:12:43.936773', '2026-05-04 14:12:43.000000', '5c3c6944dbcc45b4943712d83c52f3cd', 'a165a3b840654ff982c90871edadeb4b');
INSERT INTO `token_blacklist_outstandingtoken` VALUES (37, 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3NzkwNDEwNCwiaWF0IjoxNzc3Mjk5MzA0LCJqdGkiOiIzNDJiZGRjOTEyYTk0NDI1OWFhZWI5N2I0Yjk1MDc3NyIsInVzZXJfaWQiOiI1YzNjNjk0NC1kYmNjLTQ1YjQtOTQzNy0xMmQ4M2M1MmYzY2QifQ.RCcEOQuPDAIVWaBE-q7tYz7frgWMFASuAIjJlfl1LKc', '2026-04-27 14:15:04.147537', '2026-05-04 14:15:04.000000', '5c3c6944dbcc45b4943712d83c52f3cd', '342bddc912a944259aaeb97b4b950777');

-- ----------------------------
-- Table structure for users_user
-- ----------------------------
DROP TABLE IF EXISTS `users_user`;
CREATE TABLE `users_user`  (
  `password` varchar(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `last_login` datetime(6) NULL DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `first_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `last_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `nickname` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `avatar` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_online` tinyint(1) NOT NULL,
  `last_online` datetime(6) NULL DEFAULT NULL,
  `public_key` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `email`(`email` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users_user
-- ----------------------------
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$zjkXDqzGnhIRr9ZPKY4ehd$a8M4zw92DGxNxKEN9wzT/PYRLa/skvfynuc+3Vx9sVM=', NULL, 0, '', '', 0, 1, '2026-03-05 03:42:11.865646', '07743ec062354897906932ed129783ea', 'mading123+025@2925.com', '丁丁25', 'https://api.multiavatar.com/default.png', 1, '2026-03-14 01:26:39.712846', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAuike+G/tMasCH2K4SJwF\nWL6PEuekjSb5zOjnALvrd0gjsEPGpik43meekOFPWE7MBXRxbpp/jwUa/DFTuEkv\np45TUPx3/m15H1mdVMK/bbt/2ieuucHJiBhvQUNJsKFvE+lENyNZ+fu8iCl6a/uz\n1xEe7tTVJ+sTk1zZwwos9DMaVjqAUiPQDFZ4Nvf3O1EtbsDK30pqDIuTpxJte49q\njkY00e7++lTEN8RcLRdfsG8z6rT0KVlSqubQfL+ghBIqomFj6jS5f9/H/mb/EiTi\nmD6R/SjYy9BMpkgJC+bXNaoXBmIDZB+qt+TZn9Sb7tNR9iuDHZBKHx9owo7E1ryR\nIwIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$VXDICT0CADVSBH9wUqoctJ$Y1OjFjRMmWgq8fn7cqidHxXS08TWEJC5MT0sgMrsvW0=', NULL, 0, '', '', 0, 1, '2026-03-05 03:31:16.771136', '0d76f6f4282e44ee8385fc1228f980e1', 'mading123+024@2925.com', '丁丁24', 'https://api.multiavatar.com/default.png', 1, '2026-03-07 07:33:28.656881', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAuGiOEzuwXDVDyZf8L27H\nsYbGAyhBoZd6d8QG5XwIOjf0Na/wym03/hRxob6Ax5yA6/n3cw6AZxbm2KdPr34Q\nwtopI9ycCLnDDizSkZJ3sHk2hteFMjyxGNo9kC0qx3g23nktBCVrNN4SolmdiZNL\n8IeDA0Rp3pLstVHoehNRsK9YW2kNdP6HeuTgV/8WNoLrVUiwmXr9RipvwFZBilQW\n29750v7sKxZNq8UPnpFMGTLrcM4g4p5ARzQioDfPcKhv7yCP1i6V20IzNoZULxU/\njutXE1bE21sDWQaY5BFjXyblSdP94sxsYy6iVE45UoRW0stRDMEQpHrq4QIqyIm8\nxQIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$GzHMezC6fHs4HH9Yc0FbIO$UhB70L4uNblh6i1ZFrt368Tk5WHIKnD9E0G1sjjrO1U=', NULL, 0, '', '', 0, 1, '2026-04-27 20:34:08.929772', '30b31533677d47c39f300d22d0b290c7', 'mading123+061@2925.com', '丁丁61', 'https://api.multiavatar.com/default.png', 0, '2026-04-27 21:39:57.617291', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAn//Xj6XAvR2RZ0qNC/Vk\npPlFm7+IP0VS2l7zsu2BNCJhUeCi+vy3wFIUn07RfkSWzfTP9fm5xg67CRa4SDlc\nsm9S7jR7CT62JhiJt+9aTx8u3gnS799KM7qAzKTQhnsFwwoo6FLWManBB01/bs2X\nUfipZgduLjVyhqMJLnUQdpxisc3h8EU1J0uM/I4UXBYwkTBHA5ylzqODmoxKVzxv\n4XqbMJZPwWySaYuntNMZa0RRvsX0Ua1AujYPK81+AP5dyClEPetK/MWsffmsqr0G\n1433SBQK3kEoCRGC7qv/1SNPEc+4pkyaFMS2K5FPBE65VoyLHCmx/ULbCIJCxenQ\nbQIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$AqhYEEhBCFPXQpNBD0SQay$MJaawFuvo4jDQOu0o7mynmGmur+zlXA1+XcCIyPSudk=', NULL, 0, '', '', 0, 1, '2026-04-27 16:39:47.420926', '3e679dda1e424024b0d6324c489167f6', 'mading123+50@2925.com', '丁丁50', 'https://api.multiavatar.com/default.png', 0, NULL, '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAwO5Hoiv5TKeA8amve2A+\nBiNzkkNk0J9nOA+CDWV9h3CuY0NrzGl0OCMrskBiWXrgF6FVH+TotRHxdejiUzRf\nUZyRBhammSupNRIr4zK+hY3F5Sw8GHKZ1nG0TKqTRQNp/P2ZgQR4khOYnvIYu2JX\nmWPVAh6rtHLOjOa6V/GIXG4fiOeeZ57cg5+NPXfzfH5v530Xvzp+Qu/L1cCAsy/1\nfmX37F2IbzUeasLd89bnJo/R4oSkAe0nwe5YDEj01Pm6Ta82Wx3lK+DDpDLcAJbj\ngGwcikuFbj1gblwtUSyWVcMrM3GvZeZ5M20Or1KDAcYz/RuXf//AGPcoHpJnBwUo\nfwIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$Znj8XN3Bdgb6nAA1L9FLdG$UCw74MT0huSu1cA0r+TquaAoibZgaa0dBht4MB0y32U=', NULL, 0, '', '', 0, 1, '2026-03-07 07:35:00.805466', '53531daf69dc4d53ba9783ea3b7bbd1a', 'mading123+026@2925.com', '丁丁26', 'https://api.multiavatar.com/default.png', 1, '2026-04-27 21:43:16.530020', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAlF5vlHMt4llMn9jDmUoi\ntyFgZo4pD4DKr1hO15jxsbD79PwjbVUbd2lfvklathFWOwTeiT6/NTYT4KAaN7r8\nm8ZR7GnHbtZQxi0WYDhPTcCrxRZ7xO6ORVnZP8YgM2YE83XGdMmFgde3M2UNpRTJ\nuW1mEvB9YA/rPBYC1ngEzIZMuoMJA6ZKXcRxZpmPg34BSDqOy8KG+5jy2WbqqLQM\nCh9bFVxiaWnI8n1St3+dsyUp+l5Vjo9B1BDqymw5/Lc/HzgNT56BU9Av/Nl6K+ge\nWh2BMabOTavsAMp5rBrh3Pkb6Jrq3KY7Ciy97d1nmQR1q1QHqrRYlYo6NKGhjXzr\nHQIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$befYFalPszetQD8Hhd1fnD$EUxE7VxF0DitVmL43dJ534UIHDv5DWoqVph1awyXDCo=', NULL, 0, '', '', 0, 1, '2026-03-05 03:22:53.250639', '586f5e7089b7438886fd138640a4bd00', 'mading123+023@2925.com', '丁丁23号', 'https://api.multiavatar.com/default.png', 1, '2026-04-14 13:54:09.847936', NULL);
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$cmxu5dqLGMhrQ1aQzYYiJ8$Ke47IGBQSW6EP9/Bt9rxm/nIVAOZoYkZp7oXwfUffpo=', NULL, 0, '', '', 0, 1, '2026-03-07 07:46:48.673600', '5c3c6944dbcc45b4943712d83c52f3cd', 'mading123+027@2925.com', '丁丁27', 'https://api.multiavatar.com/default.png', 0, '2026-04-27 22:20:49.392240', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAzNFqmBBYjooaAmhv60Gv\nNkUQnfEnjiSf/RRQS5Eg0QioT0BW7yIhZnzxyW0jbvJCyKg+kzdmd8n0Hzttkuf0\nOrAszcDL1gQyWrU1ieH24ctCpd7fYFlF0C01cGHxuRN+dNYyUV7yRSCFT7EELNdd\n5nXIXomzWNCUzsnPG/Usx0b1beGrZsn/q4ulsnOBV/RUxnlXCd/ky8sxXYG6pIcP\nliFaCOCmFoNscYIfcSg5ly9N7c4ZIqxdbgBE4TIcdAW17W/7d80gbXPcUhh6TywN\n9q0aOx1n+T8VVk+/NOx9ojGw3HRt6uRm4XWYDM8XA7PCcExLS98iCoiGANAH1ZJn\nMQIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$Q5LQeAqFBVskMgf840juzA$AgrgJNYpNkiicpP75LZ6suDQZ5+Hz3o6CV8qEyDM8lU=', NULL, 0, '', '', 0, 1, '2026-04-27 19:33:56.103812', '5d036e9cd05e4b29b86f7b5790d5b721', 'mading123+060@2925.com', '丁丁60', 'https://api.multiavatar.com/default.png', 0, '2026-04-27 21:04:48.837800', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAxl2AKTKrZIQBYbePwcuJ\nk39itvsIho6vdWYCP0Qbrnkl00GMxkLWvq84ugUFJrdih/AhW28RNYUV30uC3jCI\nbzl2xDZ52wSeA6WQYbojbWSdPcba6k6UakMheEP65fJ7rGPf131s+ixqh9Pv6+jB\n1KvrKuSyjbBY4mfA3NNY1eDBcA/hnfzdSl4t4WhqDJN9gx9+/q6TqRUOwe55ZUpn\nH5BbsFC/nTKcvRQGUuRpBUCGyESz/kYWNlhT7+XaYfRkKUYNfZ6zGkGgmczFip7R\nMQUYqr5x4x+E1+OseXVqGtZhJ2QF+j0Vvk0YcNyBjKyMYIjFNV4CTEceqSynrLYC\ngwIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$MSaCezeDrZH5T8cOmH5ka0$MoJb+iWgdqwTvwYzeyIb4xm1htXD8wttSN/8VhKd/7o=', NULL, 0, '', '', 0, 1, '2026-03-03 11:46:54.262671', '960e52823b4743d1a80c53c4fb530465', 'mading123+021@2925.com', '丁丁21号', 'https://api.multiavatar.com/default.png', 0, NULL, '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAmzW48LxBHGmZn2zTEg6N\no4SGXhDOl7Gcg5tup51MBFHRLyj/y2KULpCVvomrQ89ILYLM3+m57nzov+AQfosJ\nLQiIub9q/Xz5nFuZp+Vt9khjoLAtwTAOkm1eUcYmcNdZWJrb8bxAxa0FEgOp0MbX\nNKQ2Yx39RbvRBM1FsOJzcqG9ga7K5Xl8/WjHtpPD9n1+I+XHJSTT6nTqREBUjNEP\n20Neh1OllkuaJ7Sefc5ECMYaPkrEQv3zJzF7gc25ZHXspLM1VuwAQSUMYvKi4bOW\n7FUHRz//LFoKzjD4exL7zVJ+b159SS5xcYwR9RLKJV4N+MbgBtSijDOWB1fg8dJT\njwIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$TA24f5JxrCIlKxA89uZCf0$qFN3jZT3WnWu/u9Qjqf+yAThC6tQRSWbCk0pkCCLNfc=', NULL, 0, '', '', 0, 1, '2026-02-27 14:44:04.800718', '9b7c987b18534abaa184f244c2434f26', 'mading123+010@2925.com', '丁丁10号', 'https://api.multiavatar.com/default.png', 1, '2026-02-28 03:14:52.312035', NULL);
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$XM0X9IDgRQ1VzI9VUIRaau$O8hs3i8JX5Cl0yRQ+QuSr+ocahKCwW+yag/VdWfLxGk=', NULL, 0, '', '', 0, 1, '2026-04-02 09:06:02.458707', 'c2884e1b20454f01a7d8dd48449b411f', 'mading123+040@2925.com', '丁丁40', 'https://api.multiavatar.com/default.png', 1, '2026-04-02 11:08:37.686134', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAq9BXFVuOpq7w8+V7gXpi\n+v2zgb9dWhQ5oED6wXoytdnEz/hv8Cfblkdv2Xc97XQQitHjokUDjELNH/tKN43E\n6+mAVCMxpkIvdQ460SqKxoAoji1oa1rsdOkgp2U3P2KjFRs8qTEaTS9+HHcSuvuz\n+5o7f3r1xBZ99mC5tNocbsnvFAjwGP4wLWuSnndK4TH114XmRcMpLXO2pHT4+b2N\n26zmL4957eQJwRGEFiNptgD6kZdvo433N6hF2NGZ3ZJ9T3QR92hwMHkR8NFTNdEV\nQnGgG9ULNeYRUbOV+IMFXKlTO2BY37uzvRRRZ3/N6yhV9Qt4NA5dIp8b7laSCnh2\n5wIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$d4OXY3f0kAC3s3SLubJWMd$6iQQrJ8tcVN7BM1Ch7Eyr5KBlG9UUF5KZ7adez0uQT8=', NULL, 0, '', '', 0, 1, '2026-03-03 11:46:15.299732', 'd06a6e759f1f4c2497d374933f59d616', 'mading123+20@2925.com', '丁丁20号', 'https://api.multiavatar.com/default.png', 0, NULL, '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAi6yS5tYJl4jAsDiUCTjJ\nYq3F2aLX46IJnjFmHDrrPaH0jK0ICPW4rVHBa35wBTGfVHMClz8/UudcGID6HToh\nSvq+LNLsnFaMMoRQUdisec2fe3Ek9StJ6Q1ZbqusI34TJVydqV2nahoxKEJjKoby\n8YICTjZ6Sj1gnC/kuIrt79xn9qbBva3f0GzKwSW92dsM5JhvI3EjWYKpVSVjr8Xk\nNh0BsBe2BwXbzopog/slxC0oR6zzY1d3CK5PKFYYpWjlKpyqXxJW5QwMd1t20OaY\nJ41ORdbxGRRuIxXBW6Fj90YxV3wsmpklMuL2Y6Ceh/eZFGguIN5V30ZUOEt5JcLd\n1wIDAQAB\n-----END PUBLIC KEY-----');
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$Sua0KSfODVixFOQfpXm8EK$TacJS2bQazrPuXGWCHHRGEJt+uZ9EHHV1AH3EfOo4Is=', NULL, 0, '', '', 0, 1, '2026-02-27 23:46:29.973311', 'df512df254a74d96b51281693c10653b', 'mading123+011@2925.com', '丁丁11号', 'https://api.multiavatar.com/default.png', 1, '2026-02-28 03:15:03.697225', NULL);
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$600000$edBZ80rwC0RMirkzeQ6UNY$kUIaON4Yq7+iQicYlZCp3IHbD/uXyFXVcBchLxOEvLM=', NULL, 0, '', '', 0, 1, '2026-02-28 06:31:46.779541', 'e11efbf86d544c26adada34eab271ca0', 'mading123+012@2925.com', '丁丁12号', 'https://api.multiavatar.com/default.png', 1, '2026-02-28 08:16:15.979766', NULL);
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$6SGkcvJZsiQqd3MjCTmfCS$cyZOyzlquElsSGdALQcqnwfNd7rzfjuapXxOTM0GxNo=', '2026-04-27 22:16:18.168246', 1, '', '', 1, 1, '2026-04-01 08:08:51.255706', 'e798ce80b2c9482f8058f58a6507041f', '1696752872@qq.com', '丁丁', 'https://api.multiavatar.com/default.png', 0, NULL, NULL);
INSERT INTO `users_user` VALUES ('pbkdf2_sha256$1000000$SVpzRsbDGc6fEh03uYtBp4$8/b3aLKOLjhgAddFau5HaxyHMjpyVgkMLGF3YhIP8U4=', NULL, 0, '', '', 0, 1, '2026-04-27 22:06:29.936300', 'f8372daec88d43c8af3e4456180c0fbb', 'mading123+065@2925.com', '丁丁65', 'https://api.multiavatar.com/default.png', 0, '2026-04-27 22:09:38.650051', '-----BEGIN PUBLIC KEY-----\nMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAr8EA5UYwTdodXB3Ja87R\nzjN1vo0oAuEaPUTtNFDLAoZUcd1hYzm/o/9oqCSDPGXXaR2u4cN2isJ36Tuor5fU\nWgcjIqK28gFZQvqAFFtf5r6e60Wlnp7z6mz7qui03L0xEsoOBw1jTEs2/HoAGI9A\nFGlYRNXGLAUhpLuYW2EIU18Uw7LNZxJve27C/PPNyG3Dj0jmEJ/VoW5NO/t8QH3w\nTyi9SgB1Q/fYQH9ZZA6R5Wi2oruJ9955wTsAb3WGxXCFVRbcL1YOS/bYjXC5OPRT\ni33+jQiVc9IWcBsNoZr3M0YbvsgX6wokGJrFmxsG/QbSRCmKsRwU9pcfD5Eai6ke\n3QIDAQAB\n-----END PUBLIC KEY-----');

-- ----------------------------
-- Table structure for users_user_groups
-- ----------------------------
DROP TABLE IF EXISTS `users_user_groups`;
CREATE TABLE `users_user_groups`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `users_user_groups_user_id_group_id_b88eab82_uniq`(`user_id` ASC, `group_id` ASC) USING BTREE,
  INDEX `users_user_groups_group_id_9afc8d0e_fk_auth_group_id`(`group_id` ASC) USING BTREE,
  CONSTRAINT `users_user_groups_group_id_9afc8d0e_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `users_user_groups_user_id_5f6f5a90_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users_user_groups
-- ----------------------------

-- ----------------------------
-- Table structure for users_user_user_permissions
-- ----------------------------
DROP TABLE IF EXISTS `users_user_user_permissions`;
CREATE TABLE `users_user_user_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `users_user_user_permissions_user_id_permission_id_43338c45_uniq`(`user_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `users_user_user_perm_permission_id_0b93982e_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `users_user_user_perm_permission_id_0b93982e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `users_user_user_permissions_user_id_20aca447_fk_users_user_id` FOREIGN KEY (`user_id`) REFERENCES `users_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users_user_user_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for users_verificationcode
-- ----------------------------
DROP TABLE IF EXISTS `users_verificationcode`;
CREATE TABLE `users_verificationcode`  (
  `id` char(32) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `code` varchar(6) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `purpose` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `expires_at` datetime(6) NOT NULL,
  `is_used` tinyint(1) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `users_verif_email_bd6036_idx`(`email` ASC, `purpose` ASC, `created_at` DESC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users_verificationcode
-- ----------------------------
INSERT INTO `users_verificationcode` VALUES ('041222a227054a039dc9987429bfa472', 'mading123@2925.com', '688158', 'reset_password', '2026-02-25 08:35:08.066191', '2026-02-25 08:40:08.066191', 1);
INSERT INTO `users_verificationcode` VALUES ('23099ecd22d64de3aee5cbaa06d519a9', 'mading123+001@2925.com', '084928', 'register', '2026-02-25 08:57:22.572397', '2026-02-25 09:02:22.572397', 1);
INSERT INTO `users_verificationcode` VALUES ('3bf68992e29f4c6fa6e68fe33af943cb', 'mading123@2925.com', '992612', 'reset_password', '2026-02-25 07:58:27.822679', '2026-02-25 08:03:27.822679', 1);
INSERT INTO `users_verificationcode` VALUES ('3eee5011c73944d9b6bffba76c029cf5', 'mading123+50@2925.com', '581963', 'register', '2026-04-27 16:39:33.019307', '2026-04-27 16:44:33.019307', 1);
INSERT INTO `users_verificationcode` VALUES ('4b92b348e5054cd185906231c3062420', 'mading123+065@2925.com', '483850', 'register', '2026-04-27 22:06:10.650458', '2026-04-27 22:11:10.650458', 1);
INSERT INTO `users_verificationcode` VALUES ('50f7c1a3528343f989452eee732d2715', 'mading123+025@2925.com', '274949', 'register', '2026-03-05 03:41:59.417583', '2026-03-05 03:46:59.417583', 1);
INSERT INTO `users_verificationcode` VALUES ('562e7c06cc2342629c63415b6ea49b6b', 'mading123+024@2925.com', '509361', 'register', '2026-03-05 03:30:48.766372', '2026-03-05 03:35:48.766372', 1);
INSERT INTO `users_verificationcode` VALUES ('57b8a8af297b43078021b02759bdf053', 'mading123+070@2925.com', '698704', 'register', '2026-04-27 21:52:48.117258', '2026-04-27 21:57:48.117258', 0);
INSERT INTO `users_verificationcode` VALUES ('5bf110d9aadf47bcab94b0397c6012c8', 'mading123+004@2925.com', '070702', 'register', '2026-02-25 08:20:51.103955', '2026-02-25 08:25:51.103955', 0);
INSERT INTO `users_verificationcode` VALUES ('5cf3e0f13ddc4c5c8abdee05d8532398', 'mading123+033@2925.com', '180746', 'register', '2026-02-25 08:27:35.322238', '2026-02-25 08:32:35.322238', 0);
INSERT INTO `users_verificationcode` VALUES ('5dc017c65e2949d6a1eab6be915f3b5d', 'mading123+021@2925.com', '805072', 'register', '2026-03-03 11:46:37.209897', '2026-03-03 11:51:37.209897', 1);
INSERT INTO `users_verificationcode` VALUES ('745da8b47f174574a0cc3403224aa779', 'mading123+002@2925.com', '398376', 'register', '2026-02-25 08:08:36.342185', '2026-02-25 08:13:36.342185', 0);
INSERT INTO `users_verificationcode` VALUES ('74b986e8a5cb40bda3b3ddc90c50cb82', 'mading123+023@2925.com', '407980', 'register', '2026-03-05 03:22:28.773620', '2026-03-05 03:27:28.773620', 1);
INSERT INTO `users_verificationcode` VALUES ('77bfb7ff11374bc0bc6dd617b1434cca', 'mading123+060@2925.com', '752445', 'register', '2026-04-27 19:33:37.358043', '2026-04-27 19:38:37.358043', 1);
INSERT INTO `users_verificationcode` VALUES ('7a7fe67041e943a3b1b5847cf8379e06', 'mading123+030@2925.com', '930084', 'register', '2026-04-02 08:56:38.149399', '2026-04-02 09:01:38.149399', 0);
INSERT INTO `users_verificationcode` VALUES ('84edbd92b94342a88b6a94fed32d72de', 'mading123+003@2925.com', '761676', 'register', '2026-02-25 08:18:52.381667', '2026-02-25 08:23:52.381667', 1);
INSERT INTO `users_verificationcode` VALUES ('975a6b75bd544c90886a6832fc54b83c', 'mading123+040@2925.com', '034602', 'register', '2026-04-02 09:05:48.015603', '2026-04-02 09:10:48.014613', 1);
INSERT INTO `users_verificationcode` VALUES ('9992608cb8664ebf9c07ccf1c7496680', 'mading123+012@2925.com', '436690', 'register', '2026-02-28 06:31:02.822406', '2026-02-28 06:36:02.822406', 1);
INSERT INTO `users_verificationcode` VALUES ('9d105834c1894c1b9507c019ff506a36', 'usera@example.com', '612517', 'register', '2026-02-13 03:16:50.832023', '2026-02-13 03:21:50.832023', 1);
INSERT INTO `users_verificationcode` VALUES ('9e6f7689faa3489482414b696909b5b0', 'mading123+026@2925.com', '718427', 'register', '2026-03-07 07:34:43.626648', '2026-03-07 07:39:43.626648', 1);
INSERT INTO `users_verificationcode` VALUES ('a193986e54d64c34af29e200cdd1d88a', 'mading123@2925.com', '742485', 'register', '2026-02-25 07:57:38.390025', '2026-02-25 08:02:38.390025', 1);
INSERT INTO `users_verificationcode` VALUES ('a9c5deace8da47fb889a804ea1fbbc51', 'userb@example.com', '618316', 'register', '2026-02-13 03:18:07.518635', '2026-02-13 03:23:07.518635', 1);
INSERT INTO `users_verificationcode` VALUES ('add770302ea3438a80fc32bf45a05f0b', 'mading123+020@2925.com', '493956', 'register', '2026-03-03 11:43:06.853055', '2026-03-03 11:48:06.853055', 0);
INSERT INTO `users_verificationcode` VALUES ('c08b932c261e4ee389752c6dcd205adf', 'mading123+061@2925.com', '879322', 'register', '2026-04-27 20:33:50.698752', '2026-04-27 20:38:50.698752', 1);
INSERT INTO `users_verificationcode` VALUES ('d59aa8174ad848d892c4c16226776c3b', 'mading123+027@2925.com', '903311', 'register', '2026-03-07 07:46:35.612729', '2026-03-07 07:51:35.612218', 1);
INSERT INTO `users_verificationcode` VALUES ('da90d45c8f6440a1a2832b7f7104e632', 'test@example.com', '303571', 'reset_password', '2026-02-12 13:18:47.356174', '2026-02-12 13:23:47.356174', 1);
INSERT INTO `users_verificationcode` VALUES ('defc625d0aa4496cbcb4a4c262a8cfcf', 'mading123+029@2925.com', '789504', 'register', '2026-04-02 08:55:32.605387', '2026-04-02 09:00:32.605376', 0);
INSERT INTO `users_verificationcode` VALUES ('e0e4831d243b4fd49f1045c27ac51b35', 'mading123+063@2925.com', '773061', 'register', '2026-04-27 22:04:25.443368', '2026-04-27 22:09:25.443368', 0);
INSERT INTO `users_verificationcode` VALUES ('e18637a79a724208b94e2481eb1c5dfb', 'mading123+010@2925.com', '943254', 'register', '2026-02-27 14:43:25.598796', '2026-02-27 14:48:25.598796', 1);
INSERT INTO `users_verificationcode` VALUES ('e3d5ae1a99c642c38db7df7e75e68f39', 'mading123+13@2925.com', '181656', 'register', '2026-02-28 06:52:43.716552', '2026-02-28 06:57:43.716552', 0);
INSERT INTO `users_verificationcode` VALUES ('e78bfc07a73345ada18f9dc5fd4ea3fe', 'test@example.com', '560889', 'register', '2026-02-12 13:10:50.662556', '2026-02-12 13:15:50.662556', 1);
INSERT INTO `users_verificationcode` VALUES ('f80ffaf1fbe14a4ea847fbee04b7bf5c', 'mading123+011@2925.com', '055372', 'register', '2026-02-27 23:45:42.571900', '2026-02-27 23:50:42.571900', 1);
INSERT INTO `users_verificationcode` VALUES ('f8bd2fcbe087470da2b743180fc2127e', 'mading123+20@2925.com', '048122', 'register', '2026-03-03 11:46:03.080781', '2026-03-03 11:51:03.080781', 1);

SET FOREIGN_KEY_CHECKS = 1;
