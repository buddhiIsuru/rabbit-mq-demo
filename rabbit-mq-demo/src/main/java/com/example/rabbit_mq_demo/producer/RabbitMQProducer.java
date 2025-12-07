package com.example.rabbit_mq_demo.producer;

import com.example.rabbit_mq_demo.dto.RequestDTO;
import com.example.rabbit_mq_demo.dto.ResponseDTO;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.amqp.rabbit.core.RabbitTemplate;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

@Service
public class RabbitMQProducer {

    @Value("${rabbitmq.exchange.name}")
    private String exchange;

    @Value("${rabbitmq.routing.key}")
    private String  routingKey;

    private RabbitTemplate rabbitTemplate;

    private static final Logger LOGGER= LoggerFactory.getLogger(RabbitMQProducer.class);

    public RabbitMQProducer(RabbitTemplate rabbitTemplate) {
        this.rabbitTemplate = rabbitTemplate;
    }

    public void sendMessage(RequestDTO requestDTO){
        LOGGER.info(String.format("Sending Message: [{}]", requestDTO.toString()));
        rabbitTemplate.convertAndSend(exchange, routingKey, requestDTO);
    }
}
