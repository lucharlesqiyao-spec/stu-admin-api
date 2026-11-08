DROP TABLE IF EXISTS `c_class`;
CREATE TABLE `c_class` (
  `id` int NOT NULL AUTO_INCREMENT,
  `c_name` varchar(50) CHARACTER SET armscii8 COLLATE armscii8_general_ci DEFAULT '',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1007 DEFAULT CHARSET=armscii8;

DROP TABLE IF EXISTS `c_student`;
CREATE TABLE `c_student` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(20) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `gender` varchar(10) DEFAULT NULL,
  `fav` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1007 DEFAULT CHARSET=armscii8;

DROP TABLE IF EXISTS `c_student_and_class`;
CREATE TABLE `c_student_and_class` (
  `id` int NOT NULL AUTO_INCREMENT,
  `stu_id` int DEFAULT NULL,
  `cls_id` int DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1007 DEFAULT CHARSET=armscii8;

INSERT INTO `c_class` (`id`, `c_name`) VALUES (1001, 'chuer1ban');
INSERT INTO `c_class` (`id`, `c_name`) VALUES (1002, 'chuer2ban');
INSERT INTO `c_class` (`id`, `c_name`) VALUES (1003, 'chuer3ban');

INSERT INTO `c_student` (`id`, `name`, `age`, `gender`, `fav`) VALUES (1001, 'Grace', 14, 'female', 'singing, dancing');
INSERT INTO `c_student` (`id`, `name`, `age`, `gender`, `fav`) VALUES (1002, 'Samuel', 15, 'male', 'soccer, basketball');
INSERT INTO `c_student` (`id`, `name`, `age`, `gender`, `fav`) VALUES (1003, 'Alex', 14, 'male', 'football, swimming');
INSERT INTO `c_student` (`id`, `name`, `age`, `gender`, `fav`) VALUES (1004, 'Elijah', 15, 'male', 'football, tennis');
INSERT INTO `c_student` (`id`, `name`, `age`, `gender`, `fav`) VALUES (1005, 'Jay', 15, 'male', 'eating, playing games');
INSERT INTO `c_student` (`id`, `name`, `age`, `gender`, `fav`) VALUES (1006, 'Charles', 15, 'male', 'video game, studying');

INSERT INTO `c_student_and_class` (`id`, `stu_id`, `cls_id`) VALUES (1001, 1001, 1001);
INSERT INTO `c_student_and_class` (`id`, `stu_id`, `cls_id`) VALUES (1002, 1002, 1001);
INSERT INTO `c_student_and_class` (`id`, `stu_id`, `cls_id`) VALUES (1003, 1003, 1002);
INSERT INTO `c_student_and_class` (`id`, `stu_id`, `cls_id`) VALUES (1004, 1004, 1002);
INSERT INTO `c_student_and_class` (`id`, `stu_id`, `cls_id`) VALUES (1005, 1005, 1003);
INSERT INTO `c_student_and_class` (`id`, `stu_id`, `cls_id`) VALUES (1006, 1006, 1003);