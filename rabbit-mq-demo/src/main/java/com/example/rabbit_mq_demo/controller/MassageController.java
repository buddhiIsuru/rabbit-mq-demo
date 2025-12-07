package com.example.rabbit_mq_demo.controller;

import com.example.rabbit_mq_demo.dto.RequestDTO;
import com.example.rabbit_mq_demo.producer.RabbitMQProducer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1")
public class MassageController {
    private RabbitMQProducer rabbitMQProducer;
    private static final Logger LOGGER = LoggerFactory.getLogger(MassageController.class);

    public MassageController(RabbitMQProducer rabbitMQProducer){
        this.rabbitMQProducer = rabbitMQProducer;
    }

    @PostMapping("/send-massage")
    public ResponseEntity<String> sendMessage(@RequestBody RequestDTO requestDTO){
        rabbitMQProducer.sendMessage(requestDTO);
        return ResponseEntity.ok("Massage sent to RabbitMQ");
    }
}
