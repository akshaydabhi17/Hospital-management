-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 27, 2025 at 08:44 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `hospital`
--

-- --------------------------------------------------------

--
-- Table structure for table `adlogin`
--

CREATE TABLE `adlogin` (
  `id` int(11) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `adlogin`
--

INSERT INTO `adlogin` (`id`, `email`, `password`) VALUES
(1, 'admin@gmail.com', 'admin123');

-- --------------------------------------------------------

--
-- Table structure for table `appointment`
--

CREATE TABLE `appointment` (
  `id` int(11) NOT NULL,
  `patientName` varchar(100) NOT NULL,
  `patientEmail` varchar(100) NOT NULL,
  `patientPhone` varchar(15) NOT NULL,
  `department` varchar(50) NOT NULL,
  `doctor_data` varchar(100) NOT NULL,
  `appointmentDate` date NOT NULL,
  `appointmentTime` time NOT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `appointment`
--

INSERT INTO `appointment` (`id`, `patientName`, `patientEmail`, `patientPhone`, `department`, `doctor_data`, `appointmentDate`, `appointmentTime`, `notes`) VALUES
(1, 'karna badodariya', 'karan@gmail.com', '1234567890', 'genral', 'Mr.mehta', '2025-09-30', '11:11:00', 'hiii'),
(2, 'karan badodariya', 'karan@gmail.com', '0638859987', 'general', '', '2025-09-08', '11:01:00', 'hiiiii'),
(3, 'karan badodariya', 'karan@gmail.com', '0638859987', 'cardiology', '', '2025-09-14', '11:01:00', 'hiiiii'),
(4, 'utsav', 'utsav@gmail.com', '1234567890', 'cardiology', 'Dr. Patel', '2025-09-10', '11:01:00', 'hellooo'),
(5, 'akshay', 'akshay@gmail.com', '8796543210', 'cardiology', 'Dr. Verma', '2025-09-10', '11:11:00', 'helllo '),
(8, 'amit', 'amit@gmail.com', '1234567890', 'cardiology', 'Dr. Verma', '2025-11-27', '19:36:00', 'i am comming'),
(9, 'vedant patel', 'v@gmail.com', '1234567890', 'cardiology', 'Dr. Patel', '2025-11-29', '12:12:00', 'ahsdvhsdhas');

-- --------------------------------------------------------

--
-- Table structure for table `contact`
--

CREATE TABLE `contact` (
  `id` int(10) NOT NULL,
  `name` varchar(50) NOT NULL,
  `email` varchar(50) NOT NULL,
  `phone` bigint(10) NOT NULL,
  `message` varchar(500) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `contact`
--

INSERT INTO `contact` (`id`, `name`, `email`, `phone`, `message`) VALUES
(1, 'akshay ', 'akshay@gmail.com', 6388599877, 'hiii'),
(2, 'akshay ', 'akshay@gmail.com', 6388599877, 'hiii'),
(3, 'akshay akshay', 'axay@gmail.com', 1234567890, 'hiiii'),
(4, 'akshay akshay', 'axay11@gmail.com', 1234567899, 'fsndkfnksdfsdnfjk'),
(5, 'pinakk', 'pinak@gmail.com', 13234567890, 'hello'),
(8, 'richard macwan ', 'richard15@gmail.com', 1234567890, 'hello');

-- --------------------------------------------------------

--
-- Table structure for table `register`
--

CREATE TABLE `register` (
  `userid` int(11) NOT NULL,
  `name` varchar(50) NOT NULL,
  `email` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `register`
--

INSERT INTO `register` (`userid`, `name`, `email`, `password`) VALUES
(2, 'akshay', 'akshay@gmail.com', '123'),
(3, 'pinak', 'pinak@gmail.com', '123'),
(4, 'u', 'u@gamil.com', '1'),
(6, 'rashmi', 'rashmi@gmail.com', '123'),
(7, 'dev', 'dev@gmail.com', '123456'),
(8, 'richard macwan ', 'richard15@gmail.com', '151515'),
(9, 'amit', 'amit@gmail.com', '123'),
(10, 'vedant', 'v@gmail.com', '123');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `adlogin`
--
ALTER TABLE `adlogin`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `appointment`
--
ALTER TABLE `appointment`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `contact`
--
ALTER TABLE `contact`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `register`
--
ALTER TABLE `register`
  ADD PRIMARY KEY (`userid`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `adlogin`
--
ALTER TABLE `adlogin`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `appointment`
--
ALTER TABLE `appointment`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `contact`
--
ALTER TABLE `contact`
  MODIFY `id` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `register`
--
ALTER TABLE `register`
  MODIFY `userid` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
