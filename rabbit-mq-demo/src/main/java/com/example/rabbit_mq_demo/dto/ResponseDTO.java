package com.example.rabbit_mq_demo.dto;

import lombok.*;

@Data
@Setter
@Getter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class ResponseDTO {
    private int number1;
    private int number2;
    private int sum;
    private int difference;
    private int product;
    private String aiStatus;
}
