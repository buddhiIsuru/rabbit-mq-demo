package com.example.rabbit_mq_demo.dto;

import lombok.*;

@Data
@Setter
@Getter
@ToString
@NoArgsConstructor
@AllArgsConstructor
public class RequestDTO {
    private int id;
    private int number1;
    private int number2;
}
