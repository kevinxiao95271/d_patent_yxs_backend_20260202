package com.example.patents;

import com.example.patents.config.LifescienceProperties;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.EnableConfigurationProperties;

@SpringBootApplication
@EnableConfigurationProperties(LifescienceProperties.class)
public class PatentSearchApplication {
    public static void main(String[] args) {
        SpringApplication.run(PatentSearchApplication.class, args);
    }
}
