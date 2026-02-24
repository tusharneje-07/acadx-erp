-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jun 18, 2025 at 05:55 PM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `erp_core`
--

-- --------------------------------------------------------

--
-- Table structure for table `amscore`
--

CREATE TABLE `amscore` (
  `STUDENT_UID` varchar(256) NOT NULL,
  `FULL_NAME` varchar(256) NOT NULL,
  `CRT_DATE` date NOT NULL,
  `AMS_TYPE` varchar(2) NOT NULL,
  `SUBJECT` varchar(8) NOT NULL,
  `BATCH` varchar(3) NOT NULL,
  `AMS_STATUS` int(2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `amscore`
--

-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY
-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_permission`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `centralsubject`
--

CREATE TABLE `centralsubject` (
  `SUBJECT_CODE` varchar(256) NOT NULL,
  `SUBJECT_NAME` varchar(256) NOT NULL,
  `SUBJECT_FULL_NAME` varchar(256) NOT NULL,
  `SUBJECT_FACULTY` varchar(256) NOT NULL,
  `PR1_FACULTY` varchar(256) NOT NULL,
  `PR2_FACULTY` varchar(256) NOT NULL,
  `PR3_FACULTY` varchar(256) NOT NULL,
  `USERNAME` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `centralsubject`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `corelog`
--

CREATE TABLE `corelog` (
  `username` varchar(256) NOT NULL,
  `datetime` datetime NOT NULL,
  `nameoffaculty` varchar(256) NOT NULL,
  `module` varchar(256) NOT NULL,
  `description` varchar(256) NOT NULL,
  `operation` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `corelog`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `ddfmdata`
--

CREATE TABLE `ddfmdata` (
  `ID` int(11) NOT NULL,
  `BY` varchar(256) NOT NULL,
  `DESCRIPTION` varchar(2048) NOT NULL,
  `DATE` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `ddfmdata`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_content_type`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_migrations`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_session`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `facw4a`
--

CREATE TABLE `facw4a` (
  `SUBJECT_CODE` varchar(256) NOT NULL,
  `SUBJECT_NAME` varchar(256) NOT NULL,
  `SUBJECT_FULL_NAME` varchar(256) NOT NULL,
  `SUBJECT_FACULTY` varchar(256) NOT NULL,
  `PR1_FACULTY` varchar(256) NOT NULL,
  `PR2_FACULTY` varchar(256) NOT NULL,
  `PR3_FACULTY` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `facw4a`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `facw5a`
--

CREATE TABLE `facw5a` (
  `SUBJECT_CODE` varchar(256) NOT NULL,
  `SUBJECT_NAME` varchar(256) NOT NULL,
  `SUBJECT_FULL_NAME` varchar(256) NOT NULL,
  `SUBJECT_FACULTY` varchar(256) NOT NULL,
  `PR1_FACULTY` varchar(256) NOT NULL,
  `PR2_FACULTY` varchar(256) NOT NULL,
  `PR3_FACULTY` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `facw5a`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `facw6a`
--

CREATE TABLE `facw6a` (
  `SUBJECT_CODE` varchar(256) NOT NULL,
  `SUBJECT_NAME` varchar(256) NOT NULL,
  `SUBJECT_FULL_NAME` varchar(256) NOT NULL,
  `SUBJECT_FACULTY` varchar(256) NOT NULL,
  `PR1_FACULTY` varchar(256) NOT NULL,
  `PR2_FACULTY` varchar(256) NOT NULL,
  `PR3_FACULTY` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `facw6a`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `fycwa`
--

CREATE TABLE `fycwa` (
  `ROLL_NO` int(3) DEFAULT NULL,
  `FULL_NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT` varchar(20) DEFAULT NULL,
  `STUDENT_UID` varchar(256) DEFAULT NULL,
  `BATCH` varchar(1) DEFAULT NULL,
  `STUDENT_CONTACT` varchar(15) DEFAULT NULL,
  `PARENT_CONTACT` varchar(15) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `fycwa`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `prlhodfala`
--

CREATE TABLE `prlhodfala` (
  `UID` varchar(256) NOT NULL,
  `USERNAME` varchar(256) NOT NULL,
  `PASSWORD` varchar(256) NOT NULL,
  `SECURITY_QUE` varchar(256) NOT NULL,
  `SECURITY_ANS` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `prlhodfala`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `student_login_data`
--

CREATE TABLE `student_login_data` (
  `ENROLLMENT` int(11) NOT NULL,
  `NAME` varchar(265) NOT NULL,
  `USERNAME` varchar(256) NOT NULL,
  `PASSWORD` varchar(256) NOT NULL,
  `CLASS` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `student_login_data`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycw4anoc`
--

CREATE TABLE `sycw4anoc` (
  `ROLL_NO` varchar(256) NOT NULL,
  `ENROLLMENT_NO` varchar(256) NOT NULL,
  `STUDENT_NAME` varchar(256) NOT NULL,
  `JPR` int(11) NOT NULL,
  `SEN` int(11) NOT NULL,
  `DCC` int(11) NOT NULL,
  `MIC` int(11) NOT NULL,
  `GAD` int(11) NOT NULL,
  `MASTER_STATUS` varchar(4) NOT NULL DEFAULT '1000'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycw4anoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwa`
--

CREATE TABLE `sycwa` (
  `ROLL_NO` int(3) NOT NULL,
  `FULL_NAME` varchar(256) NOT NULL,
  `ENROLLMENT` varchar(20) NOT NULL,
  `STUDENT_UID` varchar(256) NOT NULL,
  `BATCH` varchar(1) NOT NULL,
  `STUDENT_CONTACT` varchar(256) NOT NULL,
  `PARENT_CONTACT` varchar(256) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Dumping data for table `sycwa`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwadcc22414d3`
--

CREATE TABLE `sycwadcc22414d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `13` int(11) DEFAULT NULL,
  `14` int(11) DEFAULT NULL,
  `15` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwadcc22414d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwadcc22414d5`
--

CREATE TABLE `sycwadcc22414d5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `UTAVG` int(11) DEFAULT NULL,
  `PROJECT1` int(11) DEFAULT NULL,
  `PROJECT2` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwadcc22414d5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwadcc22414dnoc`
--

CREATE TABLE `sycwadcc22414dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwadcc22414dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwagad22034d3`
--

CREATE TABLE `sycwagad22034d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `13` int(11) DEFAULT NULL,
  `14` int(11) DEFAULT NULL,
  `15` int(11) DEFAULT NULL,
  `16` int(11) DEFAULT NULL,
  `17` int(11) DEFAULT NULL,
  `18` int(11) DEFAULT NULL,
  `19` int(11) DEFAULT NULL,
  `20` int(11) DEFAULT NULL,
  `21` int(11) DEFAULT NULL,
  `22` int(11) DEFAULT NULL,
  `23` int(11) DEFAULT NULL,
  `24` int(11) DEFAULT NULL,
  `25` int(11) DEFAULT NULL,
  `26` int(11) DEFAULT NULL,
  `27` int(11) DEFAULT NULL,
  `28` int(11) DEFAULT NULL,
  `29` int(11) DEFAULT NULL,
  `30` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwagad22034d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwagad22034d5`
--

CREATE TABLE `sycwagad22034d5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `UTAVG` int(11) DEFAULT NULL,
  `PROJECT1` int(11) DEFAULT NULL,
  `PROJECT2` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwagad22034d5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwagad22034dnoc`
--

CREATE TABLE `sycwagad22034dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwagad22034dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwagad22034k3`
--

CREATE TABLE `sycwagad22034k3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL,
  `STUDENT_SIGN` varchar(4) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwagad22034k3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwajpr22412d3`
--

CREATE TABLE `sycwajpr22412d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `13` int(11) DEFAULT NULL,
  `14` int(11) DEFAULT NULL,
  `15` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwajpr22412d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwajpr22412d5`
--

CREATE TABLE `sycwajpr22412d5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `UTAVG` int(11) DEFAULT NULL,
  `PROJECT1` int(11) DEFAULT NULL,
  `PROJECT2` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwajpr22412d5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwajpr22412dnoc`
--

CREATE TABLE `sycwajpr22412dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwajpr22412dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwamic22415d3`
--

CREATE TABLE `sycwamic22415d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwamic22415d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwamic22415dnoc`
--

CREATE TABLE `sycwamic22415dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwamic22415dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwasen22413d3`
--

CREATE TABLE `sycwasen22413d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwasen22413d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwasen22413d5`
--

CREATE TABLE `sycwasen22413d5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `UTAVG` int(11) DEFAULT NULL,
  `PROJECT1` int(11) DEFAULT NULL,
  `PROJECT2` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwasen22413d5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwasen22413dnoc`
--

CREATE TABLE `sycwasen22413dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwasen22413dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `sycwasen22413k5`
--

CREATE TABLE `sycwasen22413k5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `AVG` int(11) DEFAULT NULL,
  `STUDENT_SIGN` varchar(4) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sycwasen22413k5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycw5anoc`
--

CREATE TABLE `tycw5anoc` (
  `ROLL_NO` varchar(256) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `STUDENT_NAME` varchar(256) DEFAULT NULL,
  `EST` int(11) DEFAULT NULL,
  `OSY` int(11) DEFAULT NULL,
  `AJP` int(11) DEFAULT NULL,
  `STE` int(11) DEFAULT NULL,
  `CSS` int(11) DEFAULT NULL,
  `ITR` int(11) DEFAULT NULL,
  `CPP` int(11) DEFAULT NULL,
  `MASTER_STATUS` varchar(4) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycw5anoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycw6anoc`
--

CREATE TABLE `tycw6anoc` (
  `ROLL_NO` varchar(256) NOT NULL,
  `ENROLLMENT_NO` varchar(256) NOT NULL,
  `STUDENT_NAME` varchar(256) NOT NULL,
  `MGT` int(11) NOT NULL,
  `PWP` int(11) NOT NULL,
  `MAD` int(11) NOT NULL,
  `ETI` int(11) NOT NULL,
  `WBP` int(11) NOT NULL,
  `EDE` int(11) NOT NULL,
  `MASTER_STATUS` varchar(4) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycw6anoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwa`
--

CREATE TABLE `tycwa` (
  `ROLL_NO` int(3) DEFAULT NULL,
  `FULL_NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT` varchar(20) DEFAULT NULL,
  `STUDENT_UID` varchar(256) DEFAULT NULL,
  `BATCH` varchar(1) DEFAULT NULL,
  `STUDENT_CONTACT` varchar(15) DEFAULT NULL,
  `PARENT_CONTACT` varchar(15) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwa`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwamad22617d3`
--

CREATE TABLE `tycwamad22617d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `13` int(11) DEFAULT NULL,
  `14` int(11) DEFAULT NULL,
  `15` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwamad22617d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwamad22617dnoc`
--

CREATE TABLE `tycwamad22617dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwamad22617dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwapwp22616d3`
--

CREATE TABLE `tycwapwp22616d3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `13` int(11) DEFAULT NULL,
  `14` int(11) DEFAULT NULL,
  `15` int(11) DEFAULT NULL,
  `16` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwapwp22616d3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwapwp22616d5`
--

CREATE TABLE `tycwapwp22616d5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `UTAVG` int(11) DEFAULT NULL,
  `PROJECT1` int(11) DEFAULT NULL,
  `PROJECT2` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwapwp22616d5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwapwp22616dnoc`
--

CREATE TABLE `tycwapwp22616dnoc` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(10) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `LAB_MANUAL` varchar(3) DEFAULT NULL,
  `MICRO_PROJECT` varchar(3) DEFAULT NULL,
  `STATUS` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwapwp22616dnoc`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwapwp22616k3`
--

CREATE TABLE `tycwapwp22616k3` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `1` int(11) DEFAULT NULL,
  `2` int(11) DEFAULT NULL,
  `3` int(11) DEFAULT NULL,
  `4` int(11) DEFAULT NULL,
  `5` int(11) DEFAULT NULL,
  `6` int(11) DEFAULT NULL,
  `7` int(11) DEFAULT NULL,
  `8` int(11) DEFAULT NULL,
  `9` int(11) DEFAULT NULL,
  `10` int(11) DEFAULT NULL,
  `11` int(11) DEFAULT NULL,
  `12` int(11) DEFAULT NULL,
  `13` int(11) DEFAULT NULL,
  `14` int(11) DEFAULT NULL,
  `15` int(11) DEFAULT NULL,
  `16` int(11) DEFAULT NULL,
  `TOTAL` int(11) DEFAULT NULL,
  `T.E_MAX` int(11) DEFAULT NULL,
  `STUDENT_SIGN` varchar(4) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwapwp22616k3`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

-- --------------------------------------------------------

--
-- Table structure for table `tycwapwp22616k5`
--

CREATE TABLE `tycwapwp22616k5` (
  `ROLL_NO` varchar(3) DEFAULT NULL,
  `ENROLLMENT_NO` varchar(256) DEFAULT NULL,
  `EXAM_SEAT_NO` varchar(256) DEFAULT NULL,
  `NAME` varchar(256) DEFAULT NULL,
  `UT1` int(11) DEFAULT NULL,
  `UT2` int(11) DEFAULT NULL,
  `AVG` int(11) DEFAULT NULL,
  `STUDENT_SIGN` varchar(4) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tycwapwp22616k5`
--

-- INSERT BLOCK REMOVED FOR PRIVACY

--
-- Indexes for dumped tables
--

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=25;

--
-- AUTO_INCREMENT for table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
