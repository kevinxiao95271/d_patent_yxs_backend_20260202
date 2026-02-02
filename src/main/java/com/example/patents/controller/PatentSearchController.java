package com.example.patents.controller;

import com.example.patents.service.LifescienceClient;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.ExampleObject;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.responses.ApiResponses;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import org.springframework.http.MediaType;
import java.nio.charset.StandardCharsets;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class PatentSearchController {
    private final LifescienceClient client;

    public PatentSearchController(LifescienceClient client) {
        this.client = client;
    }

    @Operation(
            summary = "patent_sch_1",
            requestBody = @io.swagger.v3.oas.annotations.parameters.RequestBody(
                    required = true,
                    content = @Content(
                            mediaType = MediaType.TEXT_PLAIN_VALUE,
                            schema = @Schema(type = "string"),
                            examples = @ExampleObject(
                                    value = "发明名称 建立病毒性肝炎小鼠模型的方法 [57] 摘要\n\n本发明公开了一种建立病毒性肝炎小鼠模型的 方法。 该方法选择 100~1000pFu 量的鼠肝炎 3型 病毒(MHV-3),通过注射感染不同种系近亲繁殖 的 BALB/CJ、C3H/HEJ 和 A/J 纯系小鼠, 并观察 受感染后的小鼠的存活率和肝脏组织学变化, 从而 建立了曝发性肝炎、慢性肝炎和无症状小鼠这三种 严重程度不一、类似人类疾病过程的病毒性肝炎小 鼠模型。 该模型的建立为系统研究病毒性肝炎的 遗传调控、分子机理和防治措施提供了有力的工 具。"
                            )
                    )
            )
    )
    @ApiResponses({
            @ApiResponse(responseCode = "200", description = "OK")
    })
    @PostMapping(value = "/patent_sch_1", consumes = MediaType.TEXT_PLAIN_VALUE, produces = MediaType.APPLICATION_JSON_VALUE + ";charset=UTF-8")
    public PatentSearchResponse patentSearch(@RequestBody byte[] body) {
        String text = new String(body, StandardCharsets.UTF_8);
        Map<String, Object> result = client.runFlow(text);
        Map<String, Object> remoteResponse = asMap(result.get("remote_response"));
        String displayText = extractDisplayText(remoteResponse);
        String sessionId = extractSessionId(remoteResponse);
        return new PatentSearchResponse(
                displayText,
                sessionId,
                result.get("remote_url").toString(),
                result.get("remote_method").toString(),
                asMap(result.get("remote_request")),
                remoteResponse
        );
    }

    private String extractSessionId(Map<String, Object> remoteResponse) {
        Object sessionId = remoteResponse.get("session_id");
        return sessionId == null ? "" : sessionId.toString();
    }

    private String extractDisplayText(Map<String, Object> remoteResponse) {
        Object outputsObj = remoteResponse.get("outputs");
        if (!(outputsObj instanceof List)) {
            return "";
        }
        List<?> outputs = (List<?>) outputsObj;
        if (outputs.isEmpty()) {
            return "";
        }
        Object first = outputs.get(0);
        if (!(first instanceof Map)) {
            return "";
        }
        Map<String, Object> firstMap = asMap(first);
        Object outputsListObj = firstMap.get("outputs");
        if (!(outputsListObj instanceof List)) {
            return "";
        }
        List<?> outputsList = (List<?>) outputsListObj;
        if (outputsList.isEmpty()) {
            return "";
        }
        Map<String, Object> block = asMap(outputsList.get(0));
        Map<String, Object> results = asMap(block.get("results"));
        Map<String, Object> message = asMap(results.get("message"));
        Map<String, Object> data = asMap(message.get("data"));
        Object text = data.get("text");
        if (text instanceof String) {
            return ((String) text).trim();
        }
        Map<String, Object> artifacts = asMap(block.get("artifacts"));
        Object artifactText = artifacts.get("message");
        if (artifactText instanceof String) {
            return ((String) artifactText).trim();
        }
        return "";
    }

    @SuppressWarnings("unchecked")
    private Map<String, Object> asMap(Object value) {
        if (value instanceof Map) {
            return (Map<String, Object>) value;
        }
        return Collections.emptyMap();
    }

    public static class PatentSearchResponse {
        private String displayText;
        private String sessionId;
        private String remoteUrl;
        private String remoteMethod;
        private Map<String, Object> remoteRequest;
        private Map<String, Object> remoteResponse;

        public PatentSearchResponse(String displayText, String sessionId, String remoteUrl, String remoteMethod, Map<String, Object> remoteRequest, Map<String, Object> remoteResponse) {
            this.displayText = displayText;
            this.sessionId = sessionId;
            this.remoteUrl = remoteUrl;
            this.remoteMethod = remoteMethod;
            this.remoteRequest = remoteRequest;
            this.remoteResponse = remoteResponse;
        }

        public String getDisplayText() {
            return displayText;
        }

        public String getSessionId() {
            return sessionId;
        }

        public String getRemoteUrl() {
            return remoteUrl;
        }

        public String getRemoteMethod() {
            return remoteMethod;
        }

        public Map<String, Object> getRemoteRequest() {
            return remoteRequest;
        }

        public Map<String, Object> getRemoteResponse() {
            return remoteResponse;
        }
    }
}
