package com.example.patents.service;

import com.example.patents.config.LifescienceProperties;
import java.util.HashMap;
import java.util.Map;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.stereotype.Service;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.client.RestTemplate;

@Service
public class LifescienceClient {
    private final LifescienceProperties properties;
    private final RestTemplate restTemplate;

    public LifescienceClient(LifescienceProperties properties) {
        this.properties = properties;
        SimpleClientHttpRequestFactory factory = new SimpleClientHttpRequestFactory();
        factory.setConnectTimeout(properties.getTimeout());
        factory.setReadTimeout(properties.getTimeout());
        this.restTemplate = new RestTemplate(factory);
    }

    public Map<String, Object> runFlow(String inputValue) {
        requireNonBlank(properties.getApiKey(), "lifescience.api-key");
        requireNonBlank(properties.getFlowId(), "lifescience.flow-id");
        requireNonBlank(properties.getBaseUrl(), "lifescience.base-url");
        if (properties.isLoginEnabled()) {
            requireNonBlank(properties.getUsername(), "lifescience.username");
            requireNonBlank(properties.getPassword(), "lifescience.password");
            login();
        }
        String url = properties.getBaseUrl() + "/api/v1/run/" + properties.getFlowId();
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        headers.setAccept(MediaType.parseMediaTypes("application/json"));
        headers.set("x-api-key", properties.getApiKey());
        Map<String, Object> body = new HashMap<>();
        body.put("input_value", inputValue);
        body.put("input_type", properties.getInputType());
        body.put("output_type", properties.getOutputType());
        HttpEntity<Map<String, Object>> entity = new HttpEntity<>(body, headers);
        ResponseEntity<Map> response = restTemplate.postForEntity(url, entity, Map.class);
        Map<String, Object> result = new HashMap<>();
        result.put("remote_url", url);
        result.put("remote_method", "POST");
        result.put("remote_request", body);
        result.put("remote_response", response.getBody());
        return result;
    }

    private void requireNonBlank(String value, String name) {
        if (value == null || value.trim().isEmpty()) {
            throw new IllegalStateException(name + " is required");
        }
    }

    private void login() {
        String url = properties.getBaseUrl() + "/api/v1/login";
        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_FORM_URLENCODED);
        MultiValueMap<String, String> form = new LinkedMultiValueMap<>();
        form.add("username", properties.getUsername());
        form.add("password", properties.getPassword());
        HttpEntity<MultiValueMap<String, String>> entity = new HttpEntity<>(form, headers);
        restTemplate.postForEntity(url, entity, Map.class);
    }
}
