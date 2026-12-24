-- Focused demo schema based on supplied MariaDB table definitions; no production rows.

CREATE DATABASE IF NOT EXISTS student_lookup_demo CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE student_lookup_demo;

DROP TABLE IF EXISTS `schools`;
CREATE TABLE `schools` (
`id` int(10) UNSIGNED NOT NULL,
  `name` varchar(255) NOT NULL,
  `address` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_at` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `school_years`;
CREATE TABLE `school_years` (
`id` int(10) UNSIGNED NOT NULL,
  `name` varchar(50) NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `status` enum('active','closed') NOT NULL DEFAULT 'active',
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `grades`;
CREATE TABLE `grades` (
`id` int(10) UNSIGNED NOT NULL,
  `name` varchar(20) NOT NULL,
  `code` varchar(5) NOT NULL,
  `sort_order` int(11) NOT NULL DEFAULT 0,
PRIMARY KEY (`id`), UNIQUE KEY `uq_grades_code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `classes`;
CREATE TABLE `classes` (
`id` int(10) UNSIGNED NOT NULL,
  `class_name` varchar(20) NOT NULL,
  `grade_id` int(10) UNSIGNED NOT NULL,
  `is_selected_class` tinyint(1) NOT NULL DEFAULT 0,
  `sort_order` int(11) NOT NULL DEFAULT 0,
  `status` enum('active','inactive') NOT NULL DEFAULT 'active',
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_at` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
PRIMARY KEY (`id`), UNIQUE KEY `uq_classes_name_grade` (`class_name`,`grade_id`), KEY `idx_classes_grade` (`grade_id`), CONSTRAINT `fk_classes_grade` FOREIGN KEY (`grade_id`) REFERENCES `grades` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `students`;
CREATE TABLE `students` (
`id` int(10) UNSIGNED NOT NULL,
  `student_code` varchar(20) NOT NULL,
  `full_name` varchar(150) NOT NULL,
  `date_of_birth` date NOT NULL,
  `gender` enum('Nam','N?') NOT NULL,
  `class_id` int(10) UNSIGNED NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `status` enum('active','inactive','transferred') NOT NULL DEFAULT 'active',
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_at` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
PRIMARY KEY (`id`), UNIQUE KEY `uq_students_code` (`student_code`), KEY `idx_students_class` (`class_id`), CONSTRAINT `fk_students_class` FOREIGN KEY (`class_id`) REFERENCES `classes` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `competition_periods`;
CREATE TABLE `competition_periods` (
`id` int(10) UNSIGNED NOT NULL,
  `school_year_id` int(10) UNSIGNED NOT NULL,
  `name` varchar(100) NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `status` enum('open','closed') NOT NULL DEFAULT 'open',
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
PRIMARY KEY (`id`), KEY `idx_period_school_year` (`school_year_id`), CONSTRAINT `fk_period_school_year` FOREIGN KEY (`school_year_id`) REFERENCES `school_years` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `criteria`;
CREATE TABLE `criteria` (
`id` int(10) UNSIGNED NOT NULL,
  `code` varchar(30) NOT NULL,
  `name` varchar(100) NOT NULL,
  `max_base_score` decimal(8,2) NOT NULL,
  `description` varchar(255) DEFAULT NULL,
  `sort_order` int(11) NOT NULL DEFAULT 0,
PRIMARY KEY (`id`), UNIQUE KEY `uq_criteria_code` (`code`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `violation_types`;
CREATE TABLE `violation_types` (
`id` int(10) UNSIGNED NOT NULL,
  `criterion_id` int(10) UNSIGNED NOT NULL,
  `code` varchar(50) NOT NULL,
  `name` varchar(150) NOT NULL,
  `description` varchar(255) DEFAULT NULL,
  `category` enum('individual','class') NOT NULL DEFAULT 'individual',
  `group_key` varchar(50) DEFAULT NULL,
  `point_value` decimal(6,2) NOT NULL,
  `point_type` enum('deduction','bonus') NOT NULL DEFAULT 'deduction',
  `demote_rank` tinyint(3) UNSIGNED NOT NULL DEFAULT 0,
  `multiply_for_selected_class` tinyint(1) NOT NULL DEFAULT 1,
  `active` tinyint(1) NOT NULL DEFAULT 1,
  `sort_order` int(11) NOT NULL DEFAULT 0,
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_at` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
PRIMARY KEY (`id`), UNIQUE KEY `uq_violation_code` (`code`), KEY `idx_violation_criterion` (`criterion_id`), CONSTRAINT `fk_violation_criterion` FOREIGN KEY (`criterion_id`) REFERENCES `criteria` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `student_violations`;
CREATE TABLE `student_violations` (
`id` bigint(20) UNSIGNED NOT NULL,
  `student_id` int(10) UNSIGNED NOT NULL,
  `class_id` int(10) UNSIGNED NOT NULL,
  `period_id` int(10) UNSIGNED NOT NULL,
  `violation_type_id` int(10) UNSIGNED NOT NULL,
  `violation_date` date NOT NULL,
  `quantity` int(10) UNSIGNED NOT NULL DEFAULT 1,
  `base_point` decimal(6,2) NOT NULL,
  `multiplier` decimal(4,2) NOT NULL DEFAULT 1.00,
  `deducted_point` decimal(8,2) NOT NULL,
  `demote_rank` tinyint(3) UNSIGNED NOT NULL DEFAULT 0,
  `note` varchar(255) DEFAULT NULL,
  `created_by` int(10) UNSIGNED DEFAULT NULL,
  `created_at` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_at` datetime NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
PRIMARY KEY (`id`), KEY `idx_sv_student_date` (`student_id`,`violation_date`,`id`), KEY `idx_sv_class` (`class_id`), KEY `idx_sv_period` (`period_id`), KEY `idx_sv_type` (`violation_type_id`), CONSTRAINT `fk_sv_student` FOREIGN KEY (`student_id`) REFERENCES `students` (`id`), CONSTRAINT `fk_sv_class` FOREIGN KEY (`class_id`) REFERENCES `classes` (`id`), CONSTRAINT `fk_sv_period` FOREIGN KEY (`period_id`) REFERENCES `competition_periods` (`id`), CONSTRAINT `fk_sv_type` FOREIGN KEY (`violation_type_id`) REFERENCES `violation_types` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;