-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Apr 25, 2024 at 11:31 AM
-- Server version: 8.2.0
-- PHP Version: 8.2.13

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `saloon`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

DROP TABLE IF EXISTS `admin`;
CREATE TABLE IF NOT EXISTS `admin` (
  `Admin_id` int NOT NULL AUTO_INCREMENT,
  `Email_id` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `password` varchar(15) COLLATE utf8mb4_general_ci NOT NULL,
  `profile_pic` varchar(80) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`Admin_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`Admin_id`, `Email_id`, `password`, `profile_pic`) VALUES
(1, 'admin@gmail.com', 'admin123', '/images/admin_NMU5f8b.jpg'),
(2, '', '', '/images/1708741291169_aQsYpWb.jpg'),
(3, '', '', '/images/1708741291169_CW4EQUU.jpg'),
(4, 'admin@gmail.com', 'admin123', '/images/1708741291169_DZGNBO9.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `appointment`
--

DROP TABLE IF EXISTS `appointment`;
CREATE TABLE IF NOT EXISTS `appointment` (
  `App_id` int NOT NULL AUTO_INCREMENT,
  `Cust_id` int NOT NULL,
  `Datetime` datetime NOT NULL,
  `offer_id` int DEFAULT NULL,
  PRIMARY KEY (`App_id`),
  KEY `Cust_id` (`Cust_id`),
  KEY `offer_id` (`offer_id`)
) ENGINE=InnoDB AUTO_INCREMENT=41 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `appointment`
--

INSERT INTO `appointment` (`App_id`, `Cust_id`, `Datetime`, `offer_id`) VALUES
(1, 1, '2024-02-22 12:30:00', 2),
(2, 2, '2024-02-22 13:00:00', NULL),
(3, 3, '2024-02-16 15:15:00', NULL),
(4, 4, '2024-02-17 11:00:00', NULL),
(36, 1, '2024-04-24 12:30:00', 3);

-- --------------------------------------------------------

--
-- Table structure for table `appointment package detail`
--

DROP TABLE IF EXISTS `appointment package detail`;
CREATE TABLE IF NOT EXISTS `appointment package detail` (
  `A_P_id` int NOT NULL AUTO_INCREMENT,
  `App_id` int NOT NULL,
  `Pac_id` int NOT NULL,
  `Status` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `quantity` int NOT NULL,
  PRIMARY KEY (`A_P_id`),
  KEY `App_id` (`App_id`),
  KEY `Pac_id` (`Pac_id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `appointment package detail`
--

INSERT INTO `appointment package detail` (`A_P_id`, `App_id`, `Pac_id`, `Status`, `quantity`) VALUES
(1, 3, 1, 'Confirm', 1),
(10, 36, 1, 'Confirm', 1);

-- --------------------------------------------------------

--
-- Table structure for table `appointment service detail`
--

DROP TABLE IF EXISTS `appointment service detail`;
CREATE TABLE IF NOT EXISTS `appointment service detail` (
  `A_S_id` int NOT NULL AUTO_INCREMENT,
  `App_id` int NOT NULL,
  `Ser_id` int NOT NULL,
  `Status` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `quantity` int NOT NULL,
  PRIMARY KEY (`A_S_id`),
  KEY `App_id` (`App_id`),
  KEY `Ser_id` (`Ser_id`)
) ENGINE=InnoDB AUTO_INCREMENT=47 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `appointment service detail`
--

INSERT INTO `appointment service detail` (`A_S_id`, `App_id`, `Ser_id`, `Status`, `quantity`) VALUES
(1, 1, 2, 'Confirm', 2),
(2, 1, 4, 'Confirm', 1),
(3, 2, 8, 'Cancel', 1),
(4, 3, 12, 'Confirm', 1),
(5, 3, 10, 'Confim', 1),
(6, 4, 8, 'Confirm', 1),
(39, 36, 1, 'Confirm', 2),
(40, 36, 2, 'Confirm', 1);

-- --------------------------------------------------------

--
-- Table structure for table `area`
--

DROP TABLE IF EXISTS `area`;
CREATE TABLE IF NOT EXISTS `area` (
  `pincode` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `City_id` int NOT NULL,
  `delivery charge` int NOT NULL,
  `servicable` tinyint(1) NOT NULL,
  PRIMARY KEY (`pincode`),
  KEY `City_id` (`City_id`)
) ENGINE=InnoDB AUTO_INCREMENT=123456791 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `area`
--

INSERT INTO `area` (`pincode`, `Name`, `City_id`, `delivery charge`, `servicable`) VALUES
(380004, 'Shahpur', 1, 0, 0),
(380008, 'Maninagar', 1, 10, 1),
(382110, 'Sanand', 1, 50, 1),
(382443, 'Isanpur', 1, 5, 1),
(382715, 'kadi', 2, 70, 0),
(382721, 'kalol', 2, 80, 1),
(387375, 'Vadtal', 3, 100, 1),
(388180, 'Tarapur', 3, 0, 0);

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  KEY `auth_permission_content_type_id_2f476e4b` (`content_type_id`)
) ENGINE=MyISAM AUTO_INCREMENT=469 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add demo', 7, 'add_demo'),
(26, 'Can change demo', 7, 'change_demo'),
(27, 'Can delete demo', 7, 'delete_demo'),
(28, 'Can view demo', 7, 'view_demo'),
(29, 'Can add book', 8, 'add_book'),
(30, 'Can change book', 8, 'change_book'),
(31, 'Can delete book', 8, 'delete_book'),
(32, 'Can view book', 8, 'view_book'),
(33, 'Can add product', 9, 'add_product'),
(34, 'Can change product', 9, 'change_product'),
(35, 'Can delete product', 9, 'delete_product'),
(36, 'Can view product', 9, 'view_product'),
(37, 'Can add admin', 10, 'add_admin'),
(38, 'Can change admin', 10, 'change_admin'),
(39, 'Can delete admin', 10, 'delete_admin'),
(40, 'Can view admin', 10, 'view_admin'),
(41, 'Can add appointment', 11, 'add_appointment'),
(42, 'Can change appointment', 11, 'change_appointment'),
(43, 'Can delete appointment', 11, 'delete_appointment'),
(44, 'Can view appointment', 11, 'view_appointment'),
(45, 'Can add appointment package detail', 12, 'add_appointmentpackagedetail'),
(46, 'Can change appointment package detail', 12, 'change_appointmentpackagedetail'),
(47, 'Can delete appointment package detail', 12, 'delete_appointmentpackagedetail'),
(48, 'Can view appointment package detail', 12, 'view_appointmentpackagedetail'),
(49, 'Can add appointment service detail', 13, 'add_appointmentservicedetail'),
(50, 'Can change appointment service detail', 13, 'change_appointmentservicedetail'),
(51, 'Can delete appointment service detail', 13, 'delete_appointmentservicedetail'),
(52, 'Can view appointment service detail', 13, 'view_appointmentservicedetail'),
(53, 'Can add area', 14, 'add_area'),
(54, 'Can change area', 14, 'change_area'),
(55, 'Can delete area', 14, 'delete_area'),
(56, 'Can view area', 14, 'view_area'),
(57, 'Can add brand', 15, 'add_brand'),
(58, 'Can change brand', 15, 'change_brand'),
(59, 'Can delete brand', 15, 'delete_brand'),
(60, 'Can view brand', 15, 'view_brand'),
(61, 'Can add city', 16, 'add_city'),
(62, 'Can change city', 16, 'change_city'),
(63, 'Can delete city', 16, 'delete_city'),
(64, 'Can view city', 16, 'view_city'),
(65, 'Can add customer', 17, 'add_customer'),
(66, 'Can change customer', 17, 'change_customer'),
(67, 'Can delete customer', 17, 'delete_customer'),
(68, 'Can view customer', 17, 'view_customer'),
(69, 'Can add delivery charge', 18, 'add_deliverycharge'),
(70, 'Can change delivery charge', 18, 'change_deliverycharge'),
(71, 'Can delete delivery charge', 18, 'delete_deliverycharge'),
(72, 'Can view delivery charge', 18, 'view_deliverycharge'),
(73, 'Can add employee', 19, 'add_employee'),
(74, 'Can change employee', 19, 'change_employee'),
(75, 'Can delete employee', 19, 'delete_employee'),
(76, 'Can view employee', 19, 'view_employee'),
(77, 'Can add employee schedule', 20, 'add_employeeschedule'),
(78, 'Can change employee schedule', 20, 'change_employeeschedule'),
(79, 'Can delete employee schedule', 20, 'delete_employeeschedule'),
(80, 'Can view employee schedule', 20, 'view_employeeschedule'),
(81, 'Can add invoice', 21, 'add_invoice'),
(82, 'Can change invoice', 21, 'change_invoice'),
(83, 'Can delete invoice', 21, 'delete_invoice'),
(84, 'Can view invoice', 21, 'view_invoice'),
(85, 'Can add invoice detail', 22, 'add_invoicedetail'),
(86, 'Can change invoice detail', 22, 'change_invoicedetail'),
(87, 'Can delete invoice detail', 22, 'delete_invoicedetail'),
(88, 'Can view invoice detail', 22, 'view_invoicedetail'),
(89, 'Can add offer', 23, 'add_offer'),
(90, 'Can change offer', 23, 'change_offer'),
(91, 'Can delete offer', 23, 'delete_offer'),
(92, 'Can view offer', 23, 'view_offer'),
(93, 'Can add package', 24, 'add_package'),
(94, 'Can change package', 24, 'change_package'),
(95, 'Can delete package', 24, 'delete_package'),
(96, 'Can view package', 24, 'view_package'),
(97, 'Can add package detail', 25, 'add_packagedetail'),
(98, 'Can change package detail', 25, 'change_packagedetail'),
(99, 'Can delete package detail', 25, 'delete_packagedetail'),
(100, 'Can view package detail', 25, 'view_packagedetail'),
(101, 'Can add payment', 26, 'add_payment'),
(102, 'Can change payment', 26, 'change_payment'),
(103, 'Can delete payment', 26, 'delete_payment'),
(104, 'Can view payment', 26, 'view_payment'),
(105, 'Can add product category', 27, 'add_productcategory'),
(106, 'Can change product category', 27, 'change_productcategory'),
(107, 'Can delete product category', 27, 'delete_productcategory'),
(108, 'Can view product category', 27, 'view_productcategory'),
(109, 'Can add product detail', 28, 'add_productdetail'),
(110, 'Can change product detail', 28, 'change_productdetail'),
(111, 'Can delete product detail', 28, 'delete_productdetail'),
(112, 'Can view product detail', 28, 'view_productdetail'),
(113, 'Can add product stock', 29, 'add_productstock'),
(114, 'Can change product stock', 29, 'change_productstock'),
(115, 'Can delete product stock', 29, 'delete_productstock'),
(116, 'Can view product stock', 29, 'view_productstock'),
(117, 'Can add purchase order', 30, 'add_purchaseorder'),
(118, 'Can change purchase order', 30, 'change_purchaseorder'),
(119, 'Can delete purchase order', 30, 'delete_purchaseorder'),
(120, 'Can view purchase order', 30, 'view_purchaseorder'),
(121, 'Can add purchase order detail', 31, 'add_purchaseorderdetail'),
(122, 'Can change purchase order detail', 31, 'change_purchaseorderdetail'),
(123, 'Can delete purchase order detail', 31, 'delete_purchaseorderdetail'),
(124, 'Can view purchase order detail', 31, 'view_purchaseorderdetail'),
(125, 'Can add sell order', 32, 'add_sellorder'),
(126, 'Can change sell order', 32, 'change_sellorder'),
(127, 'Can delete sell order', 32, 'delete_sellorder'),
(128, 'Can view sell order', 32, 'view_sellorder'),
(129, 'Can add sell order detail', 33, 'add_sellorderdetail'),
(130, 'Can change sell order detail', 33, 'change_sellorderdetail'),
(131, 'Can delete sell order detail', 33, 'delete_sellorderdetail'),
(132, 'Can view sell order detail', 33, 'view_sellorderdetail'),
(133, 'Can add service', 34, 'add_service'),
(134, 'Can change service', 34, 'change_service'),
(135, 'Can delete service', 34, 'delete_service'),
(136, 'Can view service', 34, 'view_service'),
(137, 'Can add service category', 35, 'add_servicecategory'),
(138, 'Can change service category', 35, 'change_servicecategory'),
(139, 'Can delete service category', 35, 'delete_servicecategory'),
(140, 'Can view service category', 35, 'view_servicecategory'),
(141, 'Can add state', 36, 'add_state'),
(142, 'Can change state', 36, 'change_state'),
(143, 'Can delete state', 36, 'delete_state'),
(144, 'Can view state', 36, 'view_state'),
(145, 'Can add supplier', 37, 'add_supplier'),
(146, 'Can change supplier', 37, 'change_supplier'),
(147, 'Can delete supplier', 37, 'delete_supplier'),
(148, 'Can view supplier', 37, 'view_supplier'),
(149, 'Can add student', 38, 'add_student'),
(150, 'Can change student', 38, 'change_student'),
(151, 'Can delete student', 38, 'delete_student'),
(152, 'Can view student', 38, 'view_student'),
(153, 'Can add employee', 39, 'add_employee'),
(154, 'Can change employee', 39, 'change_employee'),
(155, 'Can delete employee', 39, 'delete_employee'),
(156, 'Can view employee', 39, 'view_employee'),
(157, 'Can add demo', 40, 'add_demo'),
(158, 'Can change demo', 40, 'change_demo'),
(159, 'Can delete demo', 40, 'delete_demo'),
(160, 'Can view demo', 40, 'view_demo'),
(161, 'Can add faculty', 41, 'add_faculty'),
(162, 'Can change faculty', 41, 'change_faculty'),
(163, 'Can delete faculty', 41, 'delete_faculty'),
(164, 'Can view faculty', 41, 'view_faculty'),
(165, 'Can add admin', 42, 'add_admin'),
(166, 'Can change admin', 42, 'change_admin'),
(167, 'Can delete admin', 42, 'delete_admin'),
(168, 'Can view admin', 42, 'view_admin'),
(169, 'Can add appointment', 43, 'add_appointment'),
(170, 'Can change appointment', 43, 'change_appointment'),
(171, 'Can delete appointment', 43, 'delete_appointment'),
(172, 'Can view appointment', 43, 'view_appointment'),
(173, 'Can add appointment package detail', 44, 'add_appointmentpackagedetail'),
(174, 'Can change appointment package detail', 44, 'change_appointmentpackagedetail'),
(175, 'Can delete appointment package detail', 44, 'delete_appointmentpackagedetail'),
(176, 'Can view appointment package detail', 44, 'view_appointmentpackagedetail'),
(177, 'Can add appointment service detail', 45, 'add_appointmentservicedetail'),
(178, 'Can change appointment service detail', 45, 'change_appointmentservicedetail'),
(179, 'Can delete appointment service detail', 45, 'delete_appointmentservicedetail'),
(180, 'Can view appointment service detail', 45, 'view_appointmentservicedetail'),
(181, 'Can add area', 46, 'add_area'),
(182, 'Can change area', 46, 'change_area'),
(183, 'Can delete area', 46, 'delete_area'),
(184, 'Can view area', 46, 'view_area'),
(185, 'Can add brand', 47, 'add_brand'),
(186, 'Can change brand', 47, 'change_brand'),
(187, 'Can delete brand', 47, 'delete_brand'),
(188, 'Can view brand', 47, 'view_brand'),
(189, 'Can add city', 48, 'add_city'),
(190, 'Can change city', 48, 'change_city'),
(191, 'Can delete city', 48, 'delete_city'),
(192, 'Can view city', 48, 'view_city'),
(193, 'Can add customer', 49, 'add_customer'),
(194, 'Can change customer', 49, 'change_customer'),
(195, 'Can delete customer', 49, 'delete_customer'),
(196, 'Can view customer', 49, 'view_customer'),
(197, 'Can add delivery charge', 50, 'add_deliverycharge'),
(198, 'Can change delivery charge', 50, 'change_deliverycharge'),
(199, 'Can delete delivery charge', 50, 'delete_deliverycharge'),
(200, 'Can view delivery charge', 50, 'view_deliverycharge'),
(201, 'Can add employee schedule', 51, 'add_employeeschedule'),
(202, 'Can change employee schedule', 51, 'change_employeeschedule'),
(203, 'Can delete employee schedule', 51, 'delete_employeeschedule'),
(204, 'Can view employee schedule', 51, 'view_employeeschedule'),
(205, 'Can add invoice', 52, 'add_invoice'),
(206, 'Can change invoice', 52, 'change_invoice'),
(207, 'Can delete invoice', 52, 'delete_invoice'),
(208, 'Can view invoice', 52, 'view_invoice'),
(209, 'Can add invoice detail', 53, 'add_invoicedetail'),
(210, 'Can change invoice detail', 53, 'change_invoicedetail'),
(211, 'Can delete invoice detail', 53, 'delete_invoicedetail'),
(212, 'Can view invoice detail', 53, 'view_invoicedetail'),
(213, 'Can add offer', 54, 'add_offer'),
(214, 'Can change offer', 54, 'change_offer'),
(215, 'Can delete offer', 54, 'delete_offer'),
(216, 'Can view offer', 54, 'view_offer'),
(217, 'Can add package', 55, 'add_package'),
(218, 'Can change package', 55, 'change_package'),
(219, 'Can delete package', 55, 'delete_package'),
(220, 'Can view package', 55, 'view_package'),
(221, 'Can add package detail', 56, 'add_packagedetail'),
(222, 'Can change package detail', 56, 'change_packagedetail'),
(223, 'Can delete package detail', 56, 'delete_packagedetail'),
(224, 'Can view package detail', 56, 'view_packagedetail'),
(225, 'Can add payment', 57, 'add_payment'),
(226, 'Can change payment', 57, 'change_payment'),
(227, 'Can delete payment', 57, 'delete_payment'),
(228, 'Can view payment', 57, 'view_payment'),
(229, 'Can add product', 58, 'add_product'),
(230, 'Can change product', 58, 'change_product'),
(231, 'Can delete product', 58, 'delete_product'),
(232, 'Can view product', 58, 'view_product'),
(233, 'Can add product category', 59, 'add_productcategory'),
(234, 'Can change product category', 59, 'change_productcategory'),
(235, 'Can delete product category', 59, 'delete_productcategory'),
(236, 'Can view product category', 59, 'view_productcategory'),
(237, 'Can add product detail', 60, 'add_productdetail'),
(238, 'Can change product detail', 60, 'change_productdetail'),
(239, 'Can delete product detail', 60, 'delete_productdetail'),
(240, 'Can view product detail', 60, 'view_productdetail'),
(241, 'Can add product stock', 61, 'add_productstock'),
(242, 'Can change product stock', 61, 'change_productstock'),
(243, 'Can delete product stock', 61, 'delete_productstock'),
(244, 'Can view product stock', 61, 'view_productstock'),
(245, 'Can add purchase order', 62, 'add_purchaseorder'),
(246, 'Can change purchase order', 62, 'change_purchaseorder'),
(247, 'Can delete purchase order', 62, 'delete_purchaseorder'),
(248, 'Can view purchase order', 62, 'view_purchaseorder'),
(249, 'Can add purchase order detail', 63, 'add_purchaseorderdetail'),
(250, 'Can change purchase order detail', 63, 'change_purchaseorderdetail'),
(251, 'Can delete purchase order detail', 63, 'delete_purchaseorderdetail'),
(252, 'Can view purchase order detail', 63, 'view_purchaseorderdetail'),
(253, 'Can add sell order', 64, 'add_sellorder'),
(254, 'Can change sell order', 64, 'change_sellorder'),
(255, 'Can delete sell order', 64, 'delete_sellorder'),
(256, 'Can view sell order', 64, 'view_sellorder'),
(257, 'Can add sell order detail', 65, 'add_sellorderdetail'),
(258, 'Can change sell order detail', 65, 'change_sellorderdetail'),
(259, 'Can delete sell order detail', 65, 'delete_sellorderdetail'),
(260, 'Can view sell order detail', 65, 'view_sellorderdetail'),
(261, 'Can add service', 66, 'add_service'),
(262, 'Can change service', 66, 'change_service'),
(263, 'Can delete service', 66, 'delete_service'),
(264, 'Can view service', 66, 'view_service'),
(265, 'Can add service category', 67, 'add_servicecategory'),
(266, 'Can change service category', 67, 'change_servicecategory'),
(267, 'Can delete service category', 67, 'delete_servicecategory'),
(268, 'Can view service category', 67, 'view_servicecategory'),
(269, 'Can add state', 68, 'add_state'),
(270, 'Can change state', 68, 'change_state'),
(271, 'Can delete state', 68, 'delete_state'),
(272, 'Can view state', 68, 'view_state'),
(273, 'Can add supplier', 69, 'add_supplier'),
(274, 'Can change supplier', 69, 'change_supplier'),
(275, 'Can delete supplier', 69, 'delete_supplier'),
(276, 'Can view supplier', 69, 'view_supplier'),
(277, 'Can add admin', 70, 'add_admin'),
(278, 'Can change admin', 70, 'change_admin'),
(279, 'Can delete admin', 70, 'delete_admin'),
(280, 'Can view admin', 70, 'view_admin'),
(281, 'Can add app1 book', 71, 'add_app1book'),
(282, 'Can change app1 book', 71, 'change_app1book'),
(283, 'Can delete app1 book', 71, 'delete_app1book'),
(284, 'Can view app1 book', 71, 'view_app1book'),
(285, 'Can add app1 demo', 72, 'add_app1demo'),
(286, 'Can change app1 demo', 72, 'change_app1demo'),
(287, 'Can delete app1 demo', 72, 'delete_app1demo'),
(288, 'Can view app1 demo', 72, 'view_app1demo'),
(289, 'Can add app1 product', 73, 'add_app1product'),
(290, 'Can change app1 product', 73, 'change_app1product'),
(291, 'Can delete app1 product', 73, 'delete_app1product'),
(292, 'Can view app1 product', 73, 'view_app1product'),
(293, 'Can add app1 student', 74, 'add_app1student'),
(294, 'Can change app1 student', 74, 'change_app1student'),
(295, 'Can delete app1 student', 74, 'delete_app1student'),
(296, 'Can view app1 student', 74, 'view_app1student'),
(297, 'Can add app2 demo', 75, 'add_app2demo'),
(298, 'Can change app2 demo', 75, 'change_app2demo'),
(299, 'Can delete app2 demo', 75, 'delete_app2demo'),
(300, 'Can view app2 demo', 75, 'view_app2demo'),
(301, 'Can add app2 employee', 76, 'add_app2employee'),
(302, 'Can change app2 employee', 76, 'change_app2employee'),
(303, 'Can delete app2 employee', 76, 'delete_app2employee'),
(304, 'Can view app2 employee', 76, 'view_app2employee'),
(305, 'Can add app2 faculty', 77, 'add_app2faculty'),
(306, 'Can change app2 faculty', 77, 'change_app2faculty'),
(307, 'Can delete app2 faculty', 77, 'delete_app2faculty'),
(308, 'Can view app2 faculty', 77, 'view_app2faculty'),
(309, 'Can add appointment', 78, 'add_appointment'),
(310, 'Can change appointment', 78, 'change_appointment'),
(311, 'Can delete appointment', 78, 'delete_appointment'),
(312, 'Can view appointment', 78, 'view_appointment'),
(313, 'Can add appointment package detail', 79, 'add_appointmentpackagedetail'),
(314, 'Can change appointment package detail', 79, 'change_appointmentpackagedetail'),
(315, 'Can delete appointment package detail', 79, 'delete_appointmentpackagedetail'),
(316, 'Can view appointment package detail', 79, 'view_appointmentpackagedetail'),
(317, 'Can add appointment service detail', 80, 'add_appointmentservicedetail'),
(318, 'Can change appointment service detail', 80, 'change_appointmentservicedetail'),
(319, 'Can delete appointment service detail', 80, 'delete_appointmentservicedetail'),
(320, 'Can view appointment service detail', 80, 'view_appointmentservicedetail'),
(321, 'Can add area', 81, 'add_area'),
(322, 'Can change area', 81, 'change_area'),
(323, 'Can delete area', 81, 'delete_area'),
(324, 'Can view area', 81, 'view_area'),
(325, 'Can add auth group', 82, 'add_authgroup'),
(326, 'Can change auth group', 82, 'change_authgroup'),
(327, 'Can delete auth group', 82, 'delete_authgroup'),
(328, 'Can view auth group', 82, 'view_authgroup'),
(329, 'Can add auth group permissions', 83, 'add_authgrouppermissions'),
(330, 'Can change auth group permissions', 83, 'change_authgrouppermissions'),
(331, 'Can delete auth group permissions', 83, 'delete_authgrouppermissions'),
(332, 'Can view auth group permissions', 83, 'view_authgrouppermissions'),
(333, 'Can add auth permission', 84, 'add_authpermission'),
(334, 'Can change auth permission', 84, 'change_authpermission'),
(335, 'Can delete auth permission', 84, 'delete_authpermission'),
(336, 'Can view auth permission', 84, 'view_authpermission'),
(337, 'Can add auth user', 85, 'add_authuser'),
(338, 'Can change auth user', 85, 'change_authuser'),
(339, 'Can delete auth user', 85, 'delete_authuser'),
(340, 'Can view auth user', 85, 'view_authuser'),
(341, 'Can add auth user groups', 86, 'add_authusergroups'),
(342, 'Can change auth user groups', 86, 'change_authusergroups'),
(343, 'Can delete auth user groups', 86, 'delete_authusergroups'),
(344, 'Can view auth user groups', 86, 'view_authusergroups'),
(345, 'Can add auth user user permissions', 87, 'add_authuseruserpermissions'),
(346, 'Can change auth user user permissions', 87, 'change_authuseruserpermissions'),
(347, 'Can delete auth user user permissions', 87, 'delete_authuseruserpermissions'),
(348, 'Can view auth user user permissions', 87, 'view_authuseruserpermissions'),
(349, 'Can add brand', 88, 'add_brand'),
(350, 'Can change brand', 88, 'change_brand'),
(351, 'Can delete brand', 88, 'delete_brand'),
(352, 'Can view brand', 88, 'view_brand'),
(353, 'Can add city', 89, 'add_city'),
(354, 'Can change city', 89, 'change_city'),
(355, 'Can delete city', 89, 'delete_city'),
(356, 'Can view city', 89, 'view_city'),
(357, 'Can add customer', 90, 'add_customer'),
(358, 'Can change customer', 90, 'change_customer'),
(359, 'Can delete customer', 90, 'delete_customer'),
(360, 'Can view customer', 90, 'view_customer'),
(361, 'Can add delivery charge', 91, 'add_deliverycharge'),
(362, 'Can change delivery charge', 91, 'change_deliverycharge'),
(363, 'Can delete delivery charge', 91, 'delete_deliverycharge'),
(364, 'Can view delivery charge', 91, 'view_deliverycharge'),
(365, 'Can add django admin log', 92, 'add_djangoadminlog'),
(366, 'Can change django admin log', 92, 'change_djangoadminlog'),
(367, 'Can delete django admin log', 92, 'delete_djangoadminlog'),
(368, 'Can view django admin log', 92, 'view_djangoadminlog'),
(369, 'Can add django content type', 93, 'add_djangocontenttype'),
(370, 'Can change django content type', 93, 'change_djangocontenttype'),
(371, 'Can delete django content type', 93, 'delete_djangocontenttype'),
(372, 'Can view django content type', 93, 'view_djangocontenttype'),
(373, 'Can add django migrations', 94, 'add_djangomigrations'),
(374, 'Can change django migrations', 94, 'change_djangomigrations'),
(375, 'Can delete django migrations', 94, 'delete_djangomigrations'),
(376, 'Can view django migrations', 94, 'view_djangomigrations'),
(377, 'Can add django session', 95, 'add_djangosession'),
(378, 'Can change django session', 95, 'change_djangosession'),
(379, 'Can delete django session', 95, 'delete_djangosession'),
(380, 'Can view django session', 95, 'view_djangosession'),
(381, 'Can add employee', 96, 'add_employee'),
(382, 'Can change employee', 96, 'change_employee'),
(383, 'Can delete employee', 96, 'delete_employee'),
(384, 'Can view employee', 96, 'view_employee'),
(385, 'Can add employee schedule', 97, 'add_employeeschedule'),
(386, 'Can change employee schedule', 97, 'change_employeeschedule'),
(387, 'Can delete employee schedule', 97, 'delete_employeeschedule'),
(388, 'Can view employee schedule', 97, 'view_employeeschedule'),
(389, 'Can add invoice', 98, 'add_invoice'),
(390, 'Can change invoice', 98, 'change_invoice'),
(391, 'Can delete invoice', 98, 'delete_invoice'),
(392, 'Can view invoice', 98, 'view_invoice'),
(393, 'Can add invoice detail', 99, 'add_invoicedetail'),
(394, 'Can change invoice detail', 99, 'change_invoicedetail'),
(395, 'Can delete invoice detail', 99, 'delete_invoicedetail'),
(396, 'Can view invoice detail', 99, 'view_invoicedetail'),
(397, 'Can add offer', 100, 'add_offer'),
(398, 'Can change offer', 100, 'change_offer'),
(399, 'Can delete offer', 100, 'delete_offer'),
(400, 'Can view offer', 100, 'view_offer'),
(401, 'Can add package', 101, 'add_package'),
(402, 'Can change package', 101, 'change_package'),
(403, 'Can delete package', 101, 'delete_package'),
(404, 'Can view package', 101, 'view_package'),
(405, 'Can add package detail', 102, 'add_packagedetail'),
(406, 'Can change package detail', 102, 'change_packagedetail'),
(407, 'Can delete package detail', 102, 'delete_packagedetail'),
(408, 'Can view package detail', 102, 'view_packagedetail'),
(409, 'Can add payment', 103, 'add_payment'),
(410, 'Can change payment', 103, 'change_payment'),
(411, 'Can delete payment', 103, 'delete_payment'),
(412, 'Can view payment', 103, 'view_payment'),
(413, 'Can add product', 104, 'add_product'),
(414, 'Can change product', 104, 'change_product'),
(415, 'Can delete product', 104, 'delete_product'),
(416, 'Can view product', 104, 'view_product'),
(417, 'Can add product category', 105, 'add_productcategory'),
(418, 'Can change product category', 105, 'change_productcategory'),
(419, 'Can delete product category', 105, 'delete_productcategory'),
(420, 'Can view product category', 105, 'view_productcategory'),
(421, 'Can add product detail', 106, 'add_productdetail'),
(422, 'Can change product detail', 106, 'change_productdetail'),
(423, 'Can delete product detail', 106, 'delete_productdetail'),
(424, 'Can view product detail', 106, 'view_productdetail'),
(425, 'Can add product stock', 107, 'add_productstock'),
(426, 'Can change product stock', 107, 'change_productstock'),
(427, 'Can delete product stock', 107, 'delete_productstock'),
(428, 'Can view product stock', 107, 'view_productstock'),
(429, 'Can add purchase order', 108, 'add_purchaseorder'),
(430, 'Can change purchase order', 108, 'change_purchaseorder'),
(431, 'Can delete purchase order', 108, 'delete_purchaseorder'),
(432, 'Can view purchase order', 108, 'view_purchaseorder'),
(433, 'Can add purchase order detail', 109, 'add_purchaseorderdetail'),
(434, 'Can change purchase order detail', 109, 'change_purchaseorderdetail'),
(435, 'Can delete purchase order detail', 109, 'delete_purchaseorderdetail'),
(436, 'Can view purchase order detail', 109, 'view_purchaseorderdetail'),
(437, 'Can add sell order', 110, 'add_sellorder'),
(438, 'Can change sell order', 110, 'change_sellorder'),
(439, 'Can delete sell order', 110, 'delete_sellorder'),
(440, 'Can view sell order', 110, 'view_sellorder'),
(441, 'Can add sell order detail', 111, 'add_sellorderdetail'),
(442, 'Can change sell order detail', 111, 'change_sellorderdetail'),
(443, 'Can delete sell order detail', 111, 'delete_sellorderdetail'),
(444, 'Can view sell order detail', 111, 'view_sellorderdetail'),
(445, 'Can add service', 112, 'add_service'),
(446, 'Can change service', 112, 'change_service'),
(447, 'Can delete service', 112, 'delete_service'),
(448, 'Can view service', 112, 'view_service'),
(449, 'Can add service category', 113, 'add_servicecategory'),
(450, 'Can change service category', 113, 'change_servicecategory'),
(451, 'Can delete service category', 113, 'delete_servicecategory'),
(452, 'Can view service category', 113, 'view_servicecategory'),
(453, 'Can add state', 114, 'add_state'),
(454, 'Can change state', 114, 'change_state'),
(455, 'Can delete state', 114, 'delete_state'),
(456, 'Can view state', 114, 'view_state'),
(457, 'Can add supplier', 115, 'add_supplier'),
(458, 'Can change supplier', 115, 'change_supplier'),
(459, 'Can delete supplier', 115, 'delete_supplier'),
(460, 'Can view supplier', 115, 'view_supplier'),
(461, 'Can add productcart', 116, 'add_productcart'),
(462, 'Can change productcart', 116, 'change_productcart'),
(463, 'Can delete productcart', 116, 'delete_productcart'),
(464, 'Can view productcart', 116, 'view_productcart'),
(465, 'Can add servicecart', 117, 'add_servicecart'),
(466, 'Can change servicecart', 117, 'change_servicecart'),
(467, 'Can delete servicecart', 117, 'delete_servicecart'),
(468, 'Can view servicecart', 117, 'view_servicecart');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) COLLATE utf8mb4_general_ci NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `first_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `last_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL,
  `email` varchar(254) COLLATE utf8mb4_general_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$720000$L9mtUAVcoL2gWtzNZmRiOu$u4nrUKbPTcvoWItzEPEqrmSQKDDl3aobt+r4TqYqEBQ=', '2024-01-25 09:09:46.475243', 1, 'dhvani', '', '', '', 1, 1, '2024-01-20 12:04:34.555606'),
(2, 'pbkdf2_sha256$720000$eWGJ91Nop75R21e2jGvIG1$mWYir2IiWL/46IqiwzMXtGOwOwliC3OQlfFShp5PF48=', '2024-01-25 04:55:49.927718', 1, 'esha', '', '', '', 1, 1, '2024-01-25 04:55:15.609239'),
(3, 'pbkdf2_sha256$720000$hPhxMcB2LNlGPBQucmJfl8$kfIg6WcJO8NR10BnYkWnTZ7UinE6SpXRTdu10y4BoE0=', '2024-01-30 16:27:39.175981', 1, 'admin', '', '', '', 1, 1, '2024-01-30 16:27:00.041421');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b` (`user_id`),
  KEY `auth_user_groups_group_id_97559544` (`group_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b` (`user_id`),
  KEY `auth_user_user_permissions_permission_id_1fbb5f2c` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `brand`
--

DROP TABLE IF EXISTS `brand`;
CREATE TABLE IF NOT EXISTS `brand` (
  `Brand_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Brand_id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `brand`
--

INSERT INTO `brand` (`Brand_id`, `Name`) VALUES
(1, 'Tresemme'),
(2, 'Lakeme'),
(3, 'L\'Oreal'),
(4, 'o3+');

-- --------------------------------------------------------

--
-- Table structure for table `city`
--

DROP TABLE IF EXISTS `city`;
CREATE TABLE IF NOT EXISTS `city` (
  `City_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `State_id` int NOT NULL,
  PRIMARY KEY (`City_id`),
  KEY `State_id` (`State_id`)
) ENGINE=InnoDB AUTO_INCREMENT=62 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `city`
--

INSERT INTO `city` (`City_id`, `Name`, `State_id`) VALUES
(1, 'Ahmedabad', 1),
(2, 'Mahesana', 1),
(3, 'Anand', 1),
(4, 'Jaisalmer', 2),
(5, 'jaipur', 2),
(6, 'Mumbai', 3),
(7, 'Nashik', 3);

-- --------------------------------------------------------

--
-- Table structure for table `customer`
--

DROP TABLE IF EXISTS `customer`;
CREATE TABLE IF NOT EXISTS `customer` (
  `Cust_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `DOB` date NOT NULL,
  `Gender` varchar(6) COLLATE utf8mb4_general_ci NOT NULL,
  `Contact_no` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `Address` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  `Area_id` int NOT NULL,
  `Email_id` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `Profile_pic` varchar(80) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Password` varchar(15) COLLATE utf8mb4_general_ci NOT NULL,
  `Status` varchar(8) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Cust_id`),
  KEY `customer_ibfk_1` (`Area_id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `customer`
--

INSERT INTO `customer` (`Cust_id`, `Name`, `DOB`, `Gender`, `Contact_no`, `Address`, `Area_id`, `Email_id`, `Profile_pic`, `Password`, `Status`) VALUES
(1, 'Priya Patel', '2000-11-11', 'Female', '9712533674', 'A/55 sun complex, near Doon School\r\n', 380008, 'priya@gmail.com', '/images/1713062716312.jpg', 'priya123', 'Active'),
(2, 'Prem Dave', '1990-08-12', 'Male', '8780806491', 'B/24 Alkapark society, opp.lotus school', 382443, 'prem@gmail.com', '/images/1713063189232.jpg', 'dave123', 'Active'),
(3, 'Zeel Shah', '2002-09-22', 'Female', '6353155754', 'C/12 Ishwarkrupa flat,near Suryanagar Police station', 382715, 'zeel@gmail.com', '/images/1713062744313.jpg', 'zeel@02', 'Active'),
(4, 'Raj Rana', '1999-06-16', 'Male', '9998170024', 'B/27 Alkapark society, Opp. Lotus school\r\n', 388180, 'raj@gmail.com', '4.jpg', 'Raj1999', 'Active'),
(5, 'Ved Raval', '2003-09-15', 'Male', '9998875624', 'E/34 Manhar colony, near housing, haripura\r\n', 387375, 'ved@gmail.com', NULL, 'Ved123', 'Inactive'),
(24, 'esha', '2002-12-05', 'Male', '8765432108', '', 380008, 'eshakoshti@gmail.com', NULL, 'esha123', 'Inactive');

-- --------------------------------------------------------

--
-- Table structure for table `delivery charge`
--

DROP TABLE IF EXISTS `delivery charge`;
CREATE TABLE IF NOT EXISTS `delivery charge` (
  `D_Ch_id` int NOT NULL AUTO_INCREMENT,
  `Bill_Amount` int NOT NULL,
  `Charge` int NOT NULL,
  PRIMARY KEY (`D_Ch_id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `delivery charge`
--

INSERT INTO `delivery charge` (`D_Ch_id`, `Bill_Amount`, `Charge`) VALUES
(1, 200, 50),
(2, 400, 20),
(3, 600, 10),
(13, 100, 50);

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_general_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6` (`user_id`)
) ;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=MyISAM AUTO_INCREMENT=118 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(2, 'auth', 'permission'),
(3, 'auth', 'group'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(6, 'sessions', 'session'),
(7, 'app1', 'demo'),
(8, 'app1', 'book'),
(9, 'app1', 'product'),
(10, 'app1', 'admin'),
(11, 'app1', 'appointment'),
(12, 'app1', 'appointmentpackagedetail'),
(13, 'app1', 'appointmentservicedetail'),
(14, 'app1', 'area'),
(15, 'app1', 'brand'),
(16, 'app1', 'city'),
(17, 'app1', 'customer'),
(18, 'app1', 'deliverycharge'),
(19, 'app1', 'employee'),
(20, 'app1', 'employeeschedule'),
(21, 'app1', 'invoice'),
(22, 'app1', 'invoicedetail'),
(23, 'app1', 'offer'),
(24, 'app1', 'package'),
(25, 'app1', 'packagedetail'),
(26, 'app1', 'payment'),
(27, 'app1', 'productcategory'),
(28, 'app1', 'productdetail'),
(29, 'app1', 'productstock'),
(30, 'app1', 'purchaseorder'),
(31, 'app1', 'purchaseorderdetail'),
(32, 'app1', 'sellorder'),
(33, 'app1', 'sellorderdetail'),
(34, 'app1', 'service'),
(35, 'app1', 'servicecategory'),
(36, 'app1', 'state'),
(37, 'app1', 'supplier'),
(38, 'app1', 'student'),
(39, 'app2', 'employee'),
(40, 'app2', 'demo'),
(41, 'app2', 'faculty'),
(42, 'app2', 'admin'),
(43, 'app2', 'appointment'),
(44, 'app2', 'appointmentpackagedetail'),
(45, 'app2', 'appointmentservicedetail'),
(46, 'app2', 'area'),
(47, 'app2', 'brand'),
(48, 'app2', 'city'),
(49, 'app2', 'customer'),
(50, 'app2', 'deliverycharge'),
(51, 'app2', 'employeeschedule'),
(52, 'app2', 'invoice'),
(53, 'app2', 'invoicedetail'),
(54, 'app2', 'offer'),
(55, 'app2', 'package'),
(56, 'app2', 'packagedetail'),
(57, 'app2', 'payment'),
(58, 'app2', 'product'),
(59, 'app2', 'productcategory'),
(60, 'app2', 'productdetail'),
(61, 'app2', 'productstock'),
(62, 'app2', 'purchaseorder'),
(63, 'app2', 'purchaseorderdetail'),
(64, 'app2', 'sellorder'),
(65, 'app2', 'sellorderdetail'),
(66, 'app2', 'service'),
(67, 'app2', 'servicecategory'),
(68, 'app2', 'state'),
(69, 'app2', 'supplier'),
(70, 'salonapp', 'admin'),
(71, 'salonapp', 'app1book'),
(72, 'salonapp', 'app1demo'),
(73, 'salonapp', 'app1product'),
(74, 'salonapp', 'app1student'),
(75, 'salonapp', 'app2demo'),
(76, 'salonapp', 'app2employee'),
(77, 'salonapp', 'app2faculty'),
(78, 'salonapp', 'appointment'),
(79, 'salonapp', 'appointmentpackagedetail'),
(80, 'salonapp', 'appointmentservicedetail'),
(81, 'salonapp', 'area'),
(82, 'salonapp', 'authgroup'),
(83, 'salonapp', 'authgrouppermissions'),
(84, 'salonapp', 'authpermission'),
(85, 'salonapp', 'authuser'),
(86, 'salonapp', 'authusergroups'),
(87, 'salonapp', 'authuseruserpermissions'),
(88, 'salonapp', 'brand'),
(89, 'salonapp', 'city'),
(90, 'salonapp', 'customer'),
(91, 'salonapp', 'deliverycharge'),
(92, 'salonapp', 'djangoadminlog'),
(93, 'salonapp', 'djangocontenttype'),
(94, 'salonapp', 'djangomigrations'),
(95, 'salonapp', 'djangosession'),
(96, 'salonapp', 'employee'),
(97, 'salonapp', 'employeeschedule'),
(98, 'salonapp', 'invoice'),
(99, 'salonapp', 'invoicedetail'),
(100, 'salonapp', 'offer'),
(101, 'salonapp', 'package'),
(102, 'salonapp', 'packagedetail'),
(103, 'salonapp', 'payment'),
(104, 'salonapp', 'product'),
(105, 'salonapp', 'productcategory'),
(106, 'salonapp', 'productdetail'),
(107, 'salonapp', 'productstock'),
(108, 'salonapp', 'purchaseorder'),
(109, 'salonapp', 'purchaseorderdetail'),
(110, 'salonapp', 'sellorder'),
(111, 'salonapp', 'sellorderdetail'),
(112, 'salonapp', 'service'),
(113, 'salonapp', 'servicecategory'),
(114, 'salonapp', 'state'),
(115, 'salonapp', 'supplier'),
(116, 'salonapp', 'productcart'),
(117, 'salonapp', 'servicecart');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=32 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2024-01-03 15:14:21.331069'),
(2, 'auth', '0001_initial', '2024-01-03 15:14:21.860892'),
(3, 'admin', '0001_initial', '2024-01-03 15:14:22.010430'),
(4, 'admin', '0002_logentry_remove_auto_add', '2024-01-03 15:14:22.027170'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2024-01-03 15:14:22.031659'),
(6, 'app1', '0001_initial', '2024-01-03 15:14:22.033053'),
(7, 'app1', '0002_book_product', '2024-01-03 15:14:22.053730'),
(8, 'app1', '0003_admin_appointment_appointmentpackagedetail_and_more', '2024-01-03 15:14:22.064294'),
(9, 'contenttypes', '0002_remove_content_type_name', '2024-01-03 15:14:22.133325'),
(10, 'auth', '0002_alter_permission_name_max_length', '2024-01-03 15:14:22.158101'),
(11, 'auth', '0003_alter_user_email_max_length', '2024-01-03 15:14:22.180693'),
(12, 'auth', '0004_alter_user_username_opts', '2024-01-03 15:14:22.193010'),
(13, 'auth', '0005_alter_user_last_login_null', '2024-01-03 15:14:22.217484'),
(14, 'auth', '0006_require_contenttypes_0002', '2024-01-03 15:14:22.217484'),
(15, 'auth', '0007_alter_validators_add_error_messages', '2024-01-03 15:14:22.227239'),
(16, 'auth', '0008_alter_user_username_max_length', '2024-01-03 15:14:22.249904'),
(17, 'auth', '0009_alter_user_last_name_max_length', '2024-01-03 15:14:22.282587'),
(18, 'auth', '0010_alter_group_name_max_length', '2024-01-03 15:14:22.311951'),
(19, 'auth', '0011_update_proxy_permissions', '2024-01-03 15:14:22.311951'),
(20, 'auth', '0012_alter_user_first_name_max_length', '2024-01-03 15:14:22.346910'),
(21, 'sessions', '0001_initial', '2024-01-03 15:14:22.381552'),
(22, 'app1', '0004_alter_product_table', '2024-01-11 16:40:20.699483'),
(23, 'app1', '0002_student', '2024-01-12 11:34:30.541162'),
(24, 'app2', '0001_initial', '2024-01-12 11:34:30.551164'),
(25, 'app2', '0002_rename_demo_employee_rename_did_employee_eid', '2024-01-12 11:34:30.589204'),
(26, 'app2', '0003_demo_faculty', '2024-01-12 11:34:30.604848'),
(27, 'app2', '0004_demo_address_faculty_salary', '2024-01-12 11:34:30.683632'),
(28, 'app2', '0005_admin_appointment_appointmentpackagedetail_and_more', '2024-01-12 11:34:30.696632'),
(29, 'salonapp', '0001_initial', '2024-01-25 04:58:54.799579'),
(30, 'salonapp', '0002_delete_app1book_delete_app1demo_delete_app1product_and_more', '2024-02-08 02:35:22.009909'),
(31, 'salonapp', '0003_productcart_servicecart', '2024-03-07 12:49:25.123610');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_general_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('c7z9wxlmn131348jt0kpeuf56fj34jgc', 'eyJhaWQiOjEsImVpZCI6MSwiY2lkIjoxfQ:1regF6:iTi1Y4wHfzC_Uil5F8bdT9PLD_sd6ckzTmd8RYaHgYI', '2024-03-11 19:02:24.586573'),
('fhsgf2tpmdrhv1t3rihnjsrmb5wm0i9v', 'eyJhaWQiOjEsImNpZCI6MSwiZWlkIjoxfQ:1rh3Vf:tijE4xfODSMdZH69wh6BbdRv17dOFZUtU5-2_Y0nroQ', '2024-03-18 08:17:19.228521'),
('jjkrb29zlhvp6hmukbs1ejkj95pvhhde', 'eyJjaWQiOjEsImFpZCI6MSwiZWlkIjoxfQ:1rmPko:F0_z32R3AW0Y0RWZlAsv6EpSNKV-g8AA5BV99nfGcok', '2024-04-02 03:03:06.633424'),
('hvwaqxk3f4mz61ilgjzc8phne0btwehd', 'eyJjaWQiOjEsImFpZCI6MSwiZWlkIjo2fQ:1rnew7:e6GpP-HQKoBF57lsniobjtubF8HD6i6ABIw6pc9wrhA', '2024-04-05 13:27:55.631657'),
('37nretxjuv7rmaotlrxzk8ugojh4ns6z', 'eyJjaWQiOjEsImFpZCI6MSwiZWlkIjoxfQ:1rzwQg:D9kBkEopLWGCIBpjxiW1gE2rI5273QxW42pq3X1dQFQ', '2024-05-09 10:34:14.358204');

-- --------------------------------------------------------

--
-- Table structure for table `employee`
--

DROP TABLE IF EXISTS `employee`;
CREATE TABLE IF NOT EXISTS `employee` (
  `Emp_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `DOB` date NOT NULL,
  `Gender` varchar(6) COLLATE utf8mb4_general_ci NOT NULL,
  `Contact_no` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `Address` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  `Area_id` int NOT NULL,
  `Email_id` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `Joining_Date` date NOT NULL,
  `Profile_pic` varchar(80) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Password` varchar(15) COLLATE utf8mb4_general_ci NOT NULL,
  `status` varchar(8) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Emp_id`),
  KEY `Area_id` (`Area_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `employee`
--

INSERT INTO `employee` (`Emp_id`, `Name`, `DOB`, `Gender`, `Contact_no`, `Address`, `Area_id`, `Email_id`, `Joining_Date`, `Profile_pic`, `Password`, `status`) VALUES
(1, 'Vina Patel', '2000-11-12', 'Female', '9712535678', 'E/34 Mahisagar flat,behind kumkum school', 380008, 'vina@gmail.com', '2022-01-01', '/images/1713062839088.jpg', 'vina123', 'active'),
(2, 'Jiya Dave', '1990-09-11', 'Female', '8976543521', 'c-12 vijaypark app. near shiv temple, rangolinagar', 382443, 'jiya@gmail.com', '2012-10-18', '/images/1713062897340_1CW9x2O.jpg', 'jiya123', 'Active'),
(3, 'Esha shah', '2002-01-11', 'Female', '6353155754', 'A/55 Sun complex, near Doon  school        \r\n', 382110, 'shah@gmail.com', '2022-12-23', '/images/cust_145QJxC.jpg', 'shah@02', 'Active'),
(4, 'Neel Rana', '1999-01-12', 'Male', '9998170024', 'B/24 Alkapark society, Opp. Lotus school\r\n', 382443, 'rana@gmail.com', '2022-01-23', '/images/1713063156518.jpg', 'Neel1999', 'Active'),
(5, 'Aryan Raval', '1998-10-15', 'Male', '9998751234', 'E/34 Manahar colony, near housing,haripura', 380008, 'aryan@gmail.com', '2015-01-19', '5.jpg', 'aryan123', 'Active');

-- --------------------------------------------------------

--
-- Table structure for table `employee schedule`
--

DROP TABLE IF EXISTS `employee schedule`;
CREATE TABLE IF NOT EXISTS `employee schedule` (
  `Emp_S_id` int NOT NULL AUTO_INCREMENT,
  `Emp_id` int NOT NULL,
  `Ser_id` int NOT NULL,
  `App_id` int NOT NULL,
  `Status` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Emp_S_id`),
  KEY `Emp_id` (`Emp_id`),
  KEY `App_id` (`App_id`),
  KEY `Ser_id` (`Ser_id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `employee schedule`
--

INSERT INTO `employee schedule` (`Emp_S_id`, `Emp_id`, `Ser_id`, `App_id`, `Status`) VALUES
(1, 1, 2, 1, 'Confirm'),
(2, 2, 2, 1, 'Confirm'),
(3, 4, 4, 1, 'Confirm'),
(4, 3, 12, 3, 'Confirm'),
(5, 1, 10, 3, 'Confirm');

-- --------------------------------------------------------

--
-- Table structure for table `invoice`
--

DROP TABLE IF EXISTS `invoice`;
CREATE TABLE IF NOT EXISTS `invoice` (
  `Inv_id` int NOT NULL AUTO_INCREMENT,
  `App_id` int NOT NULL,
  `Date` date NOT NULL,
  `Net_price` int DEFAULT NULL,
  `Offer _id` int DEFAULT NULL,
  `Discount` int DEFAULT NULL,
  `Amount` int DEFAULT NULL,
  PRIMARY KEY (`Inv_id`),
  KEY `Offer _id` (`Offer _id`),
  KEY `App_id` (`App_id`)
) ENGINE=InnoDB AUTO_INCREMENT=44 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `invoice`
--

INSERT INTO `invoice` (`Inv_id`, `App_id`, `Date`, `Net_price`, `Offer _id`, `Discount`, `Amount`) VALUES
(1, 1, '2024-02-22', 900, 2, 90, 810),
(2, 3, '2024-02-16', 2600, NULL, NULL, NULL),
(3, 4, '2024-02-17', 100, NULL, NULL, NULL),
(38, 36, '2024-04-24', 2300, 3, 250, 2050);

-- --------------------------------------------------------

--
-- Table structure for table `invoice detail`
--

DROP TABLE IF EXISTS `invoice detail`;
CREATE TABLE IF NOT EXISTS `invoice detail` (
  `Inv_D_id` int NOT NULL AUTO_INCREMENT,
  `Inv-id` int NOT NULL,
  `App_ser_id` int DEFAULT NULL,
  `App_pac__id` int DEFAULT NULL,
  `quantity` int NOT NULL,
  `Price` int NOT NULL,
  PRIMARY KEY (`Inv_D_id`),
  KEY `App_pac__id` (`App_pac__id`),
  KEY `App_ser_id` (`App_ser_id`),
  KEY `Inv-id` (`Inv-id`)
) ENGINE=InnoDB AUTO_INCREMENT=51 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `invoice detail`
--

INSERT INTO `invoice detail` (`Inv_D_id`, `Inv-id`, `App_ser_id`, `App_pac__id`, `quantity`, `Price`) VALUES
(1, 1, 1, NULL, 2, 200),
(2, 1, 2, NULL, 1, 500),
(3, 2, 4, NULL, 1, 300),
(4, 2, 5, NULL, 1, 300),
(5, 2, NULL, 1, 1, 2000),
(6, 3, 6, NULL, 1, 100),
(37, 38, 39, NULL, 2, 50),
(38, 38, 40, NULL, 1, 200),
(39, 38, NULL, 1, 1, 2000);

-- --------------------------------------------------------

--
-- Table structure for table `offer`
--

DROP TABLE IF EXISTS `offer`;
CREATE TABLE IF NOT EXISTS `offer` (
  `Offer_id` int NOT NULL AUTO_INCREMENT,
  `Offer_Code` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `Discount_per` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `Min_Amount` int NOT NULL,
  `Max_Discount` int NOT NULL,
  `Status` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `image` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Offer_id`)
) ENGINE=InnoDB AUTO_INCREMENT=40 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `offer`
--

INSERT INTO `offer` (`Offer_id`, `Offer_Code`, `Discount_per`, `Min_Amount`, `Max_Discount`, `Status`, `image`) VALUES
(1, 'Diwali Special', '20', 300, 150, 'Inactive', '/images/1708741291169_fHYyGOr.jpg'),
(2, 'Extra10', '10', 200, 100, 'Active', '/images/1711204099456.jpg'),
(3, 'Summer20', '25', 400, 250, 'Active', '/images/1711204181061.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `package`
--

DROP TABLE IF EXISTS `package`;
CREATE TABLE IF NOT EXISTS `package` (
  `Pac_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(30) COLLATE utf8mb4_general_ci NOT NULL,
  `Session` int NOT NULL,
  `Price` int NOT NULL,
  `image` varchar(80) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`Pac_id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `package`
--

INSERT INTO `package` (`Pac_id`, `Name`, `Session`, `Price`, `image`) VALUES
(1, 'Facial Package', 1, 2000, '/images/1711201147558_bVIifPG.jpg'),
(2, 'Acne Treatment', 6, 18000, '/images/1711201233515.jpg'),
(3, 'Bridal Sitting', 3, 25000, '/images/1708741426945.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `package detail`
--

DROP TABLE IF EXISTS `package detail`;
CREATE TABLE IF NOT EXISTS `package detail` (
  `Pac_D-id` int NOT NULL AUTO_INCREMENT,
  `Pac_id` int NOT NULL,
  `Ser_id` int NOT NULL,
  `Quantitty` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Pac_D-id`),
  KEY `Pac_id` (`Pac_id`),
  KEY `Ser_id` (`Ser_id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `package detail`
--

INSERT INTO `package detail` (`Pac_D-id`, `Pac_id`, `Ser_id`, `Quantitty`) VALUES
(5, 2, 2, '1 time'),
(6, 2, 4, '3 time'),
(21, 3, 1, '1 time'),
(22, 3, 3, '3 '),
(23, 3, 12, '1 time'),
(24, 3, 43, '1 tiime'),
(26, 1, 1, '1 time'),
(27, 1, 3, '1 time'),
(28, 1, 12, '1 time');

-- --------------------------------------------------------

--
-- Table structure for table `payment`
--

DROP TABLE IF EXISTS `payment`;
CREATE TABLE IF NOT EXISTS `payment` (
  `P_id` int NOT NULL AUTO_INCREMENT,
  `Date` date NOT NULL,
  `Status` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `Sell-id` int DEFAULT NULL,
  `app_id` int DEFAULT NULL,
  `amount` int DEFAULT NULL,
  `Description` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`P_id`),
  KEY `Sell-id` (`Sell-id`),
  KEY `app_id` (`app_id`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `payment`
--

INSERT INTO `payment` (`P_id`, `Date`, `Status`, `Sell-id`, `app_id`, `amount`, `Description`) VALUES
(1, '2024-03-12', 'Paid', 1, NULL, NULL, NULL),
(2, '2024-02-22', 'Paid', NULL, 1, NULL, NULL),
(3, '2024-02-16', 'Paid', NULL, 3, NULL, NULL),
(4, '2024-03-28', 'Paid', 3, NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `product`
--

DROP TABLE IF EXISTS `product`;
CREATE TABLE IF NOT EXISTS `product` (
  `Pro_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `Brand_id` int NOT NULL,
  `Pro_Cat_id` int NOT NULL,
  `description` varchar(300) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`Pro_id`),
  KEY `Brand_id` (`Brand_id`),
  KEY `Pro_Cat_id` (`Pro_Cat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product`
--

INSERT INTO `product` (`Pro_id`, `Name`, `Brand_id`, `Pro_Cat_id`, `description`) VALUES
(1, 'Keratin Smooth Shampoo', 1, 1, 'Enriched with keratin, the shampoo adds a weightless body and shine to your hair. It instantly detangles hair and helps prevent static and tangles, while providing long lasting nourishment to hair.'),
(2, 'Anti Breakage Conditioner', 1, 2, 'Reinforcing formula infused with vitamin B6 and Biotin, for instant reduced Breakage.\nHair is stronger, more resistant, and easier to brush with continued use.\n'),
(3, 'Gel Primer', 3, 3, 'Infallible lasting primer, L\'Oreal first priming base that mattifies and hydrates the skin'),
(4, 'Damage Remedy Spa', 4, 4, 'O3+ Professional Damage Remedy Hair Mask is a unique formula which will deliver immediately noticeable results.\n'),
(5, 'Matt Primer', 2, 3, 'Matt Primer that helps mask blemishes, dark circles and fine lines. The concealer comes with a built in primer that reduces pores and blurs dark spots for a smooth base and natural matte finish.');

-- --------------------------------------------------------

--
-- Table structure for table `productcart`
--

DROP TABLE IF EXISTS `productcart`;
CREATE TABLE IF NOT EXISTS `productcart` (
  `procart_id` int NOT NULL AUTO_INCREMENT,
  `pro_d_id` int NOT NULL,
  `cust_id` int NOT NULL,
  `quantity` int NOT NULL,
  `price` int NOT NULL,
  `total amount` int NOT NULL,
  `image` varchar(80) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`procart_id`),
  KEY `cust_id` (`cust_id`),
  KEY `pro_d_id` (`pro_d_id`)
) ENGINE=InnoDB AUTO_INCREMENT=86 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `product category`
--

DROP TABLE IF EXISTS `product category`;
CREATE TABLE IF NOT EXISTS `product category` (
  `Pro_Cat_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Pro_Cat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product category`
--

INSERT INTO `product category` (`Pro_Cat_id`, `Name`) VALUES
(1, 'Shampoo'),
(2, 'Conditioner'),
(3, 'Primer'),
(4, 'Hair spa');

-- --------------------------------------------------------

--
-- Table structure for table `product  detail`
--

DROP TABLE IF EXISTS `product  detail`;
CREATE TABLE IF NOT EXISTS `product  detail` (
  `Pro_D_id` int NOT NULL AUTO_INCREMENT,
  `Pro_id` int NOT NULL,
  `Quantity` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `Price` int NOT NULL,
  `Image` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`Pro_D_id`),
  KEY `Pro_id` (`Pro_id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product  detail`
--

INSERT INTO `product  detail` (`Pro_D_id`, `Pro_id`, `Quantity`, `Price`, `Image`) VALUES
(1, 1, '250ml', 799, '/images/1708742775013.jpg'),
(2, 1, '85ml', 370, '/images/31k73xKVBUL.jpg'),
(3, 3, '25ml', 500, '/images/40211008-3_1-loreal-paris-infallible-lasting-primer.jpg'),
(4, 4, '200ml', 399, '/images/MP000000018018164_1316Wx1468H_202306202024202.jpeg'),
(5, 4, '50ml', 100, '/images/images_f4N4TN6.jpeg'),
(6, 2, '100ml', 300, '/images/15097-4896-1669791575.jpg'),
(7, 2, '500ml', 1200, '/images/tresemme-anti-breakage-conditioner-828ml-500x500.jpeg'),
(8, 5, '30ml', 800, '/images/29617_S10-8901030964534_800x.jpg'),
(9, 5, '60ml', 1600, '/images/lakme-absolute-blur-perfect-primer.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `product stock`
--

DROP TABLE IF EXISTS `product stock`;
CREATE TABLE IF NOT EXISTS `product stock` (
  `Stiock_id` int NOT NULL AUTO_INCREMENT,
  `Pro_D_id` int NOT NULL,
  `Mfg_Date` date NOT NULL,
  `Exp_Date` date NOT NULL,
  `Quantity` int NOT NULL,
  PRIMARY KEY (`Stiock_id`),
  KEY `Pro_D_id` (`Pro_D_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product stock`
--

INSERT INTO `product stock` (`Stiock_id`, `Pro_D_id`, `Mfg_Date`, `Exp_Date`, `Quantity`) VALUES
(1, 1, '2023-01-01', '2025-01-01', 16),
(2, 1, '2023-02-19', '2024-09-08', 10),
(3, 3, '2023-02-20', '2024-09-29', 16),
(4, 6, '2023-03-02', '2025-04-04', 28),
(5, 6, '2023-03-02', '2026-11-14', 30),
(6, 3, '2023-04-12', '2025-11-12', 19),
(7, 1, '2023-06-09', '2026-12-12', 28),
(8, 6, '2023-09-10', '2025-09-11', 18),
(9, 5, '2024-01-09', '2026-02-19', 9);

-- --------------------------------------------------------

--
-- Table structure for table `purchase order`
--

DROP TABLE IF EXISTS `purchase order`;
CREATE TABLE IF NOT EXISTS `purchase order` (
  `Pur_id` int NOT NULL AUTO_INCREMENT,
  `Date` date NOT NULL,
  `Sup_id` int NOT NULL,
  `Amount` int NOT NULL,
  PRIMARY KEY (`Pur_id`),
  KEY `Sup_id` (`Sup_id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `purchase order`
--

INSERT INTO `purchase order` (`Pur_id`, `Date`, `Sup_id`, `Amount`) VALUES
(1, '2023-07-10', 1, 7400),
(2, '2023-07-11', 1, 5560),
(3, '2023-08-11', 2, 1900),
(4, '2023-08-13', 4, 9900);

-- --------------------------------------------------------

--
-- Table structure for table `purchase order detail`
--

DROP TABLE IF EXISTS `purchase order detail`;
CREATE TABLE IF NOT EXISTS `purchase order detail` (
  `Pur_D_id` int NOT NULL AUTO_INCREMENT,
  `Pur_id` int NOT NULL,
  `Pro_D_id` int NOT NULL,
  `Quantity` int NOT NULL,
  `Price` int NOT NULL,
  PRIMARY KEY (`Pur_D_id`),
  KEY `Pur_id` (`Pur_id`),
  KEY `purchase order detail_ibfk_1` (`Pro_D_id`)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `purchase order detail`
--

INSERT INTO `purchase order detail` (`Pur_D_id`, `Pur_id`, `Pro_D_id`, `Quantity`, `Price`) VALUES
(1, 1, 1, 10, 500),
(2, 1, 2, 12, 200),
(3, 2, 3, 12, 180),
(4, 2, 4, 20, 170),
(5, 3, 3, 10, 190),
(6, 4, 8, 15, 500),
(7, 4, 9, 12, 200);

-- --------------------------------------------------------

--
-- Table structure for table `sell order`
--

DROP TABLE IF EXISTS `sell order`;
CREATE TABLE IF NOT EXISTS `sell order` (
  `Sell-id` int NOT NULL AUTO_INCREMENT,
  `Cust_id` int NOT NULL,
  `Date` date NOT NULL,
  `Offer _id` int DEFAULT NULL,
  `discount` int DEFAULT NULL,
  `Track_URL` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  `Net_price` int DEFAULT NULL,
  `Amount` int DEFAULT NULL,
  `Status` varchar(11) COLLATE utf8mb4_general_ci NOT NULL,
  `deliver charge` int NOT NULL,
  PRIMARY KEY (`Sell-id`),
  KEY `Cust_id` (`Cust_id`),
  KEY `Offer _id` (`Offer _id`)
) ENGINE=InnoDB AUTO_INCREMENT=59 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sell order`
--

INSERT INTO `sell order` (`Sell-id`, `Cust_id`, `Date`, `Offer _id`, `discount`, `Track_URL`, `Net_price`, `Amount`, `Status`, `deliver charge`) VALUES
(1, 1, '2024-03-12', 2, 100, 'http://www.demo.com/blog/xyz12\n', 1799, 1709, 'Confirm', 10),
(2, 2, '2024-03-12', NULL, NULL, '', 1200, 1205, 'Pending', 5),
(3, 3, '2024-03-28', NULL, NULL, 'http://example.com/abc670', 1098, 1168, 'Confirm', 70),
(4, 1, '2024-03-29', NULL, NULL, '', 1600, 1610, 'Cancel', 10);

-- --------------------------------------------------------

--
-- Table structure for table `sell order detail`
--

DROP TABLE IF EXISTS `sell order detail`;
CREATE TABLE IF NOT EXISTS `sell order detail` (
  `Sell_D_id` int NOT NULL AUTO_INCREMENT,
  `Sell_id` int NOT NULL,
  `Pro_D_id` int NOT NULL,
  `Quantity` int NOT NULL,
  `Price` int NOT NULL,
  PRIMARY KEY (`Sell_D_id`),
  KEY `Pro_D_id` (`Pro_D_id`),
  KEY `Sell_id` (`Sell_id`)
) ENGINE=InnoDB AUTO_INCREMENT=61 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `sell order detail`
--

INSERT INTO `sell order detail` (`Sell_D_id`, `Sell_id`, `Pro_D_id`, `Quantity`, `Price`) VALUES
(1, 1, 1, 1, 799),
(2, 1, 3, 2, 500),
(3, 2, 7, 1, 1200),
(4, 3, 4, 2, 399),
(5, 3, 6, 1, 300),
(6, 4, 8, 2, 800);

-- --------------------------------------------------------

--
-- Table structure for table `service`
--

DROP TABLE IF EXISTS `service`;
CREATE TABLE IF NOT EXISTS `service` (
  `Ser_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(30) COLLATE utf8mb4_general_ci NOT NULL,
  `Ser_Cat_id` int NOT NULL,
  `Price` int NOT NULL,
  `Duration` varchar(11) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `Image` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  `Description` varchar(300) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`Ser_id`),
  KEY `Ser_Cat_id` (`Ser_Cat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=44 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `service`
--

INSERT INTO `service` (`Ser_id`, `Name`, `Ser_Cat_id`, `Price`, `Duration`, `Image`, `Description`) VALUES
(1, 'Eyebrow', 1, 50, NULL, '/images/eyebrow_1Bjm2Ie.jpg', 'Only threading of Eyebrow.\r\nIn Eyebrow removes the entire hair including root, rather than cutting it.\r\nEyebrow shapes are S-shaped, straight, round, thick, thin.'),
(2, 'Full  Face Threading', 1, 200, NULL, '/images/v2.i794121.w1600.h1215.x21840CF1.jpg', 'Full Face threading is a thin cotton thread to pluck out unwanted hair at the follicle level.\r\nIt\'s an ancient beauty method appreciated for its precision, effectiveness and hygiene.\r\n'),
(3, 'O3+ Facial', 2, 2000, '1 hr 30 min', '/images/1708978861448.jpg', 'instant shine & glow facial for all skin types. Brightens, moisturizes and purifies the skin.\r\nLeaves the skin soft and hydrated.'),
(4, 'Lotus Acne Facial', 2, 500, '1 hr', '/images/1708978728119_l9u60GM.jpg', 'This white lotus facial kit acts the deeper cellular level and works towards skin lightening by means of deep cellular cleansing.'),
(5, 'Sugar Hand Wax', 3, 150, NULL, '/images/1708740575496.jpg', 'Sugar waxing is a method of hair removal that works by pulling out hairs from the skin using a sticky sugar-based paste.'),
(6, 'Cream leg wax', 3, 300, NULL, '/images/1709023523165.jpg', 'Soft touch herbal cream wax is made purely from natural and herbal ingredients. It is in the form of a without heating. '),
(7, 'Clean Shaw', 4, 100, NULL, '/images/shaving.jpg', ''),
(8, 'Beard Shaping', 4, 100, NULL, '/images/1708742255039.jpg', ''),
(9, 'Hair cut', 5, 150, 'None', '/images/1708742656457.jpg', 'Hair will be cut with different shapes'),
(10, 'Layers cut', 5, 300, 'None', '/images/5-cute-long-hair-with-layers-B6C9RvUndr7.jpg', 'Layer cuts add volume to the hair and give the illusion of naturally thicker strands. It is a classy hairstyle that is more elegant edgy.'),
(12, 'Fruit Bleach (Face)', 7, 300, '40 min', '/images/1708739998949_vtlt2SR.jpg', 'Brightens the complexion. Gives the face soft, radiant and & luminous effect. Fruit bleach cream is a perfectly natural combinations of fruits extracts such as papaya, pineapple, lemon. '),
(13, 'o3+ D-Tane', 8, 300, '30 min', '/images/o3-1.jpg', 'O3+ D-Tan pack is a face pack that is designed to help reduce the appearance of dark spots and tan, brighten the skin complexion and provide a healthy glow.'),
(15, 'Matrix Hair Spa', 9, 400, '35 min', '/images/Hair-Treatment-Best-SPA-Deals-In-Chennai_jQ5lqdO.jpg', 'Matrix hair spa cares smooth, straight professional ultra smoothing mask helps treat dry, coarse and chemically straightened hair.'),
(18, 'Crystal  Manicure', 11, 700, NULL, '/images/manos.jpg', 'In crystal manicure treatment formulated to protect and renew hands, nail.'),
(41, 'Messy Hair Style', 6, 700, NULL, '/images/sddefault.jpg', ''),
(42, 'Simple Makeup ', 10, 1000, NULL, '/images/90e60491fd8cef22e665531a5c754498.jpg', 'The formulation of simple makeup is a natural  and light brightens look. It is simple look.'),
(43, 'Hd Makeup', 10, 2500, NULL, '/images/images.jpeg', 'The formulation of HD makeup products, especially foundations, is that they are far more heavy-duty and don\'t melt when it comes to long-wear or when it comes into contact with high levels of heat and lights.');

-- --------------------------------------------------------

--
-- Table structure for table `servicecart`
--

DROP TABLE IF EXISTS `servicecart`;
CREATE TABLE IF NOT EXISTS `servicecart` (
  `sercart_id` int NOT NULL AUTO_INCREMENT,
  `cust_id` int NOT NULL,
  `price` int NOT NULL,
  `total amount` int NOT NULL,
  `service_id` int DEFAULT NULL,
  `package_id` int DEFAULT NULL,
  `quantity` int NOT NULL,
  PRIMARY KEY (`sercart_id`),
  KEY `package_id` (`package_id`),
  KEY `service_id` (`service_id`),
  KEY `cust_id` (`cust_id`)
) ENGINE=InnoDB AUTO_INCREMENT=102 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `servicecart`
--

INSERT INTO `servicecart` (`sercart_id`, `cust_id`, `price`, `total amount`, `service_id`, `package_id`, `quantity`) VALUES
(101, 24, 200, 200, 2, NULL, 1);

-- --------------------------------------------------------

--
-- Table structure for table `service category`
--

DROP TABLE IF EXISTS `service category`;
CREATE TABLE IF NOT EXISTS `service category` (
  `Ser_Cat_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL,
  `image` varchar(80) COLLATE utf8mb4_general_ci DEFAULT NULL,
  PRIMARY KEY (`Ser_Cat_id`)
) ENGINE=InnoDB AUTO_INCREMENT=39 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `service category`
--

INSERT INTO `service category` (`Ser_Cat_id`, `Name`, `image`) VALUES
(1, 'Threading', NULL),
(2, 'Facial', NULL),
(3, 'Wax', NULL),
(4, 'Beard Shaving', NULL),
(5, 'Hair cut', NULL),
(6, 'Hair Style', NULL),
(7, 'Bleach', NULL),
(8, 'D-Tane', NULL),
(9, 'Hair spa', NULL),
(10, 'Make up', NULL),
(11, 'Manicure', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `state`
--

DROP TABLE IF EXISTS `state`;
CREATE TABLE IF NOT EXISTS `state` (
  `State_id` int NOT NULL AUTO_INCREMENT,
  `Name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`State_id`)
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `state`
--

INSERT INTO `state` (`State_id`, `Name`) VALUES
(1, 'Gujarat'),
(2, 'Rajasthan'),
(3, 'Maharashtra');

-- --------------------------------------------------------

--
-- Table structure for table `supplier`
--

DROP TABLE IF EXISTS `supplier`;
CREATE TABLE IF NOT EXISTS `supplier` (
  `Sup_id` int NOT NULL AUTO_INCREMENT,
  `Contact_name` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `Contact_no` varchar(10) COLLATE utf8mb4_general_ci NOT NULL,
  `Gender` varchar(6) COLLATE utf8mb4_general_ci NOT NULL,
  `Email _id` varchar(25) COLLATE utf8mb4_general_ci NOT NULL,
  `Company_name` varchar(15) COLLATE utf8mb4_general_ci NOT NULL,
  `Address` varchar(80) COLLATE utf8mb4_general_ci NOT NULL,
  `Area_id` int NOT NULL,
  PRIMARY KEY (`Sup_id`),
  KEY `Area_id` (`Area_id`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `supplier`
--

INSERT INTO `supplier` (`Sup_id`, `Contact_name`, `Contact_no`, `Gender`, `Email _id`, `Company_name`, `Address`, `Area_id`) VALUES
(1, 'Veer Zala', '9712533674', 'Male', 'veer@gmail.com', 'Tresemme', 'B/67 Keshav complex, near police station, pachkuva\r\n', 382721),
(2, 'Ved Patel', '9998786543', 'Male', 'ved@gmail.com', 'Lakeme', '98 sun complex, beside shiv temple , rangolinager\r\n', 382443),
(3, 'Mahi Shah', '9712563440', 'Female', 'mahi@gmail.com', 'L’ Oreal', 'B/23 Radhe villa, 4th floor, beside, Rajhansh hotel\r\n', 382715),
(4, 'Neel Rana', '8787654321', 'Male', 'neel@gmail.com', 'O3+', '12 Kalika shop, opposite BRT bus station\r\n', 380008),
(5, 'Meet Vyash', '7878341289', 'Male', 'meet@gmail.com', 'Lakeme', 'B/67 Keshav complex, near police station, pachkuva\r\n', 388180);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `appointment`
--
ALTER TABLE `appointment`
  ADD CONSTRAINT `appointment_ibfk_1` FOREIGN KEY (`Cust_id`) REFERENCES `customer` (`Cust_id`),
  ADD CONSTRAINT `appointment_ibfk_2` FOREIGN KEY (`offer_id`) REFERENCES `offer` (`Offer_id`) ON DELETE RESTRICT ON UPDATE RESTRICT;

--
-- Constraints for table `appointment package detail`
--
ALTER TABLE `appointment package detail`
  ADD CONSTRAINT `appointment package detail_ibfk_1` FOREIGN KEY (`App_id`) REFERENCES `appointment` (`App_id`),
  ADD CONSTRAINT `appointment package detail_ibfk_2` FOREIGN KEY (`Pac_id`) REFERENCES `package` (`Pac_id`);

--
-- Constraints for table `appointment service detail`
--
ALTER TABLE `appointment service detail`
  ADD CONSTRAINT `appointment service detail_ibfk_1` FOREIGN KEY (`App_id`) REFERENCES `appointment` (`App_id`),
  ADD CONSTRAINT `appointment service detail_ibfk_2` FOREIGN KEY (`Ser_id`) REFERENCES `service` (`Ser_id`);

--
-- Constraints for table `area`
--
ALTER TABLE `area`
  ADD CONSTRAINT `area_ibfk_1` FOREIGN KEY (`City_id`) REFERENCES `city` (`City_id`);

--
-- Constraints for table `city`
--
ALTER TABLE `city`
  ADD CONSTRAINT `city_ibfk_1` FOREIGN KEY (`State_id`) REFERENCES `state` (`State_id`);

--
-- Constraints for table `customer`
--
ALTER TABLE `customer`
  ADD CONSTRAINT `customer_ibfk_1` FOREIGN KEY (`Area_id`) REFERENCES `area` (`pincode`);

--
-- Constraints for table `employee`
--
ALTER TABLE `employee`
  ADD CONSTRAINT `employee_ibfk_1` FOREIGN KEY (`Area_id`) REFERENCES `area` (`pincode`);

--
-- Constraints for table `employee schedule`
--
ALTER TABLE `employee schedule`
  ADD CONSTRAINT `employee schedule_ibfk_1` FOREIGN KEY (`Emp_id`) REFERENCES `employee` (`Emp_id`),
  ADD CONSTRAINT `employee schedule_ibfk_2` FOREIGN KEY (`App_id`) REFERENCES `appointment` (`App_id`),
  ADD CONSTRAINT `employee schedule_ibfk_3` FOREIGN KEY (`Ser_id`) REFERENCES `service` (`Ser_id`);

--
-- Constraints for table `invoice`
--
ALTER TABLE `invoice`
  ADD CONSTRAINT `invoice_ibfk_2` FOREIGN KEY (`Offer _id`) REFERENCES `offer` (`Offer_id`),
  ADD CONSTRAINT `invoice_ibfk_3` FOREIGN KEY (`App_id`) REFERENCES `appointment` (`App_id`) ON DELETE RESTRICT ON UPDATE RESTRICT;

--
-- Constraints for table `invoice detail`
--
ALTER TABLE `invoice detail`
  ADD CONSTRAINT `invoice detail_ibfk_1` FOREIGN KEY (`App_pac__id`) REFERENCES `appointment package detail` (`A_P_id`),
  ADD CONSTRAINT `invoice detail_ibfk_2` FOREIGN KEY (`App_ser_id`) REFERENCES `appointment service detail` (`A_S_id`),
  ADD CONSTRAINT `invoice detail_ibfk_3` FOREIGN KEY (`Inv-id`) REFERENCES `invoice` (`Inv_id`);

--
-- Constraints for table `package detail`
--
ALTER TABLE `package detail`
  ADD CONSTRAINT `package detail_ibfk_1` FOREIGN KEY (`Pac_id`) REFERENCES `package` (`Pac_id`),
  ADD CONSTRAINT `package detail_ibfk_2` FOREIGN KEY (`Ser_id`) REFERENCES `service` (`Ser_id`);

--
-- Constraints for table `payment`
--
ALTER TABLE `payment`
  ADD CONSTRAINT `payment_ibfk_2` FOREIGN KEY (`Sell-id`) REFERENCES `sell order` (`Sell-id`),
  ADD CONSTRAINT `payment_ibfk_3` FOREIGN KEY (`app_id`) REFERENCES `appointment` (`App_id`) ON DELETE RESTRICT ON UPDATE RESTRICT;

--
-- Constraints for table `product`
--
ALTER TABLE `product`
  ADD CONSTRAINT `product_ibfk_1` FOREIGN KEY (`Brand_id`) REFERENCES `brand` (`Brand_id`),
  ADD CONSTRAINT `product_ibfk_2` FOREIGN KEY (`Pro_Cat_id`) REFERENCES `product category` (`Pro_Cat_id`);

--
-- Constraints for table `productcart`
--
ALTER TABLE `productcart`
  ADD CONSTRAINT `productcart_ibfk_1` FOREIGN KEY (`cust_id`) REFERENCES `customer` (`Cust_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  ADD CONSTRAINT `productcart_ibfk_2` FOREIGN KEY (`pro_d_id`) REFERENCES `product  detail` (`Pro_D_id`) ON DELETE RESTRICT ON UPDATE RESTRICT;

--
-- Constraints for table `product  detail`
--
ALTER TABLE `product  detail`
  ADD CONSTRAINT `product  detail_ibfk_1` FOREIGN KEY (`Pro_id`) REFERENCES `product` (`Pro_id`);

--
-- Constraints for table `product stock`
--
ALTER TABLE `product stock`
  ADD CONSTRAINT `product stock_ibfk_1` FOREIGN KEY (`Pro_D_id`) REFERENCES `product  detail` (`Pro_D_id`);

--
-- Constraints for table `purchase order`
--
ALTER TABLE `purchase order`
  ADD CONSTRAINT `purchase order_ibfk_1` FOREIGN KEY (`Sup_id`) REFERENCES `supplier` (`Sup_id`);

--
-- Constraints for table `purchase order detail`
--
ALTER TABLE `purchase order detail`
  ADD CONSTRAINT `purchase order detail_ibfk_1` FOREIGN KEY (`Pro_D_id`) REFERENCES `product  detail` (`Pro_D_id`),
  ADD CONSTRAINT `purchase order detail_ibfk_2` FOREIGN KEY (`Pur_id`) REFERENCES `purchase order` (`Pur_id`);

--
-- Constraints for table `sell order`
--
ALTER TABLE `sell order`
  ADD CONSTRAINT `sell order_ibfk_1` FOREIGN KEY (`Cust_id`) REFERENCES `customer` (`Cust_id`),
  ADD CONSTRAINT `sell order_ibfk_3` FOREIGN KEY (`Offer _id`) REFERENCES `offer` (`Offer_id`);

--
-- Constraints for table `sell order detail`
--
ALTER TABLE `sell order detail`
  ADD CONSTRAINT `sell order detail_ibfk_1` FOREIGN KEY (`Pro_D_id`) REFERENCES `product  detail` (`Pro_D_id`),
  ADD CONSTRAINT `sell order detail_ibfk_2` FOREIGN KEY (`Sell_id`) REFERENCES `sell order` (`Sell-id`);

--
-- Constraints for table `service`
--
ALTER TABLE `service`
  ADD CONSTRAINT `service_ibfk_1` FOREIGN KEY (`Ser_Cat_id`) REFERENCES `service category` (`Ser_Cat_id`);

--
-- Constraints for table `servicecart`
--
ALTER TABLE `servicecart`
  ADD CONSTRAINT `servicecart_ibfk_1` FOREIGN KEY (`package_id`) REFERENCES `package` (`Pac_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  ADD CONSTRAINT `servicecart_ibfk_2` FOREIGN KEY (`service_id`) REFERENCES `service` (`Ser_id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  ADD CONSTRAINT `servicecart_ibfk_3` FOREIGN KEY (`cust_id`) REFERENCES `customer` (`Cust_id`) ON DELETE RESTRICT ON UPDATE RESTRICT;

--
-- Constraints for table `supplier`
--
ALTER TABLE `supplier`
  ADD CONSTRAINT `supplier_ibfk_1` FOREIGN KEY (`Area_id`) REFERENCES `area` (`pincode`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
