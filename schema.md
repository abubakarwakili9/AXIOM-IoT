# AXIOM-IoT Schema

> Auto-generated from current CSVs on disk.


---

## Source
`publication_datasets/AXIOM-IoT_modelready_20250917_115424.csv`

- **Rows (approx):** 52,500

- **Detected columns:** 90


### Core Flow

- `src_port` — dtype: `float64` — missing(sample): 0.00%
- `dst_port` — dtype: `float64` — missing(sample): 0.00%
- `duration` — dtype: `float64` — missing(sample): 0.00%
- `orig_bytes` — dtype: `float64` — missing(sample): 0.00%
- `resp_bytes` — dtype: `float64` — missing(sample): 0.00%
- `orig_pkts` — dtype: `float64` — missing(sample): 0.00%
- `resp_pkts` — dtype: `float64` — missing(sample): 0.00%

### DNS

- `dns_rcode` — dtype: `float64` — missing(sample): 0.00%
- `dns_AA` — dtype: `bool` — missing(sample): 0.00%
- `dns_TC` — dtype: `bool` — missing(sample): 0.00%
- `dns_RD` — dtype: `bool` — missing(sample): 0.00%
- `dns_RA` — dtype: `bool` — missing(sample): 0.00%
- `dns_query_length` — dtype: `float64` — missing(sample): 0.00%

### Derived

- `bytes_per_second` — dtype: `float64` — missing(sample): 0.00%
- `pkts_per_second` — dtype: `float64` — missing(sample): 0.00%
- `bytes_ratio` — dtype: `float64` — missing(sample): 0.00%
- `pkts_ratio` — dtype: `float64` — missing(sample): 0.00%

### MQTT

- `mqtt_topic_length` — dtype: `float64` — missing(sample): 0.00%
- `mqtt_payload_size` — dtype: `float64` — missing(sample): 0.00%
- `mqtt_qos` — dtype: `float64` — missing(sample): 0.00%
- `mqtt_message_rate` — dtype: `float64` — missing(sample): 0.00%

### Other

- `conn_state` — dtype: `object` — missing(sample): 0.00%
- `history` — dtype: `object` — missing(sample): 0.00%
- `local_orig` — dtype: `bool` — missing(sample): 0.00%
- `local_resp` — dtype: `bool` — missing(sample): 0.00%
- `threat_actor_ttp_match` — dtype: `float64` — missing(sample): 0.00%
- `attack_chain_position` — dtype: `int64` — missing(sample): 0.00%
- `vlan_id` — dtype: `float64` — missing(sample): 0.00%
- `ip_ttl` — dtype: `float64` — missing(sample): 0.00%
- `firmware_hash_mismatch` — dtype: `bool` — missing(sample): 0.00%
- `certificate_chain_anomaly` — dtype: `bool` — missing(sample): 0.00%
- `build_environment_compromise` — dtype: `bool` — missing(sample): 0.00%
- `dependency_confusion` — dtype: `bool` — missing(sample): 0.00%
- `model_accuracy_degradation` — dtype: `float64` — missing(sample): 53.50%
- `gradient_anomaly_score` — dtype: `float64` — missing(sample): 53.50%
- `federated_round_participation` — dtype: `bool` — missing(sample): 0.00%
- `inference_latency_increase` — dtype: `float64` — missing(sample): 53.50%
- `model_output_confidence` — dtype: `float64` — missing(sample): 53.50%
- `icmp_type` — dtype: `float64` — missing(sample): 99.10%
- `icmp_code` — dtype: `float64` — missing(sample): 99.10%
- `icmp_payload_size` — dtype: `float64` — missing(sample): 99.10%
- `icmp_packet_rate` — dtype: `float64` — missing(sample): 99.10%
- `icmp_sequence` — dtype: `float64` — missing(sample): 99.10%
- `icmp_identifier` — dtype: `float64` — missing(sample): 99.10%
- `tcp_syn_rate` — dtype: `float64` — missing(sample): 99.00%
- `tcp_window_size` — dtype: `float64` — missing(sample): 99.00%
- `tcp_options_length` — dtype: `float64` — missing(sample): 99.00%
- `tcp_connection_success_rate` — dtype: `float64` — missing(sample): 99.00%
- `tcp_rst_rate` — dtype: `float64` — missing(sample): 99.00%
- `tcp_retransmission_rate` — dtype: `float64` — missing(sample): 99.00%
- `wifi_deauth_rate` — dtype: `float64` — missing(sample): 98.60%
- `wifi_reason_code` — dtype: `float64` — missing(sample): 98.60%
- `wifi_target_broadcast` — dtype: `object` — missing(sample): 98.60%
- `wifi_frame_spoofing` — dtype: `object` — missing(sample): 98.60%
- `wifi_channel` — dtype: `float64` — missing(sample): 98.60%
- `wifi_signal_strength` — dtype: `float64` — missing(sample): 98.60%
- `arp_request_rate` — dtype: `float64` — missing(sample): 98.80%
- `arp_opcode` — dtype: `float64` — missing(sample): 98.80%
- `arp_gratuitous` — dtype: `object` — missing(sample): 98.80%
- `arp_mac_randomization` — dtype: `object` — missing(sample): 98.80%
- `arp_cache_timeout` — dtype: `float64` — missing(sample): 98.80%
- `arp_response_time` — dtype: `float64` — missing(sample): 98.80%
- `scan_ports_contacted` — dtype: `float64` — missing(sample): 97.70%
- `scan_rate_pps` — dtype: `float64` — missing(sample): 97.70%
- `scan_tcp_flags` — dtype: `object` — missing(sample): 97.70%
- `scan_response_analysis` — dtype: `object` — missing(sample): 97.70%
- `scan_timeout` — dtype: `float64` — missing(sample): 97.70%
- `scan_randomization` — dtype: `object` — missing(sample): 97.70%
- `is_failed_conn` — dtype: `int64` — missing(sample): 0.00%
- `is_external_src` — dtype: `int64` — missing(sample): 0.00%
- `is_external_dst` — dtype: `int64` — missing(sample): 0.00%
- `geolocation_risk_score` — dtype: `float64` — missing(sample): 0.00%
- `reputation_score` — dtype: `float64` — missing(sample): 0.00%
- `lateral_movement_indicator` — dtype: `bool` — missing(sample): 0.00%
- `signature_evasion_score` — dtype: `float64` — missing(sample): 0.00%
- `behavioral_anomaly_score` — dtype: `float64` — missing(sample): 0.00%
- `is_adversarial` — dtype: `bool` — missing(sample): 0.00%

### SCADA/Industrial

- `scada_protocol` — dtype: `object` — missing(sample): 34.00%
- `scada_function_code` — dtype: `float64` — missing(sample): 34.00%
- `scada_packet_size` — dtype: `float64` — missing(sample): 34.00%
- `scada_response_time` — dtype: `float64` — missing(sample): 34.00%
- `scada_register_address` — dtype: `float64` — missing(sample): 34.00%
- `scada_unit_id` — dtype: `float64` — missing(sample): 34.00%
- `scada_transaction_id` — dtype: `float64` — missing(sample): 34.00%

### TLS/SSL

- `ssl_established` — dtype: `bool` — missing(sample): 0.00%

### Target

- `label` — dtype: `int64` — missing(sample): 0.00%

### Temporal

- `hour_of_day` — dtype: `int64` — missing(sample): 0.00%
- `day_of_week` — dtype: `int64` — missing(sample): 0.00%
- `is_weekend` — dtype: `int64` — missing(sample): 0.00%
- `is_business_hours` — dtype: `int64` — missing(sample): 0.00%

---

## Source
`publication_datasets/AXIOM-IoT_20250917_115424.csv`

- **Rows (approx):** 52,500

- **Detected columns:** 109


### Core Flow

- `src_ip` — dtype: `object` — missing(sample): 0.00%
- `dst_ip` — dtype: `object` — missing(sample): 0.00%
- `src_port` — dtype: `float64` — missing(sample): 0.00%
- `dst_port` — dtype: `float64` — missing(sample): 0.00%
- `duration` — dtype: `float64` — missing(sample): 0.00%
- `orig_bytes` — dtype: `float64` — missing(sample): 0.00%
- `resp_bytes` — dtype: `float64` — missing(sample): 0.00%
- `orig_pkts` — dtype: `float64` — missing(sample): 0.00%
- `resp_pkts` — dtype: `float64` — missing(sample): 0.00%

### DNS

- `dns_query` — dtype: `object` — missing(sample): 2.70%
- `dns_qtype` — dtype: `object` — missing(sample): 2.70%
- `dns_rcode` — dtype: `float64` — missing(sample): 0.00%
- `dns_AA` — dtype: `bool` — missing(sample): 0.00%
- `dns_TC` — dtype: `bool` — missing(sample): 0.00%
- `dns_RD` — dtype: `bool` — missing(sample): 0.00%
- `dns_RA` — dtype: `bool` — missing(sample): 0.00%
- `dns_query_length` — dtype: `float64` — missing(sample): 0.00%

### Derived

- `bytes_per_second` — dtype: `float64` — missing(sample): 0.00%
- `pkts_per_second` — dtype: `float64` — missing(sample): 0.00%
- `bytes_ratio` — dtype: `float64` — missing(sample): 0.00%
- `pkts_ratio` — dtype: `float64` — missing(sample): 0.00%

### MQTT

- `mqtt_topic_length` — dtype: `float64` — missing(sample): 0.00%
- `mqtt_payload_size` — dtype: `float64` — missing(sample): 0.00%
- `mqtt_qos` — dtype: `float64` — missing(sample): 0.00%
- `mqtt_message_rate` — dtype: `float64` — missing(sample): 0.00%

### Other

- `timestamp` — dtype: `object` — missing(sample): 0.00%
- `device_type` — dtype: `object` — missing(sample): 0.00%
- `protocol` — dtype: `object` — missing(sample): 0.00%
- `conn_state` — dtype: `object` — missing(sample): 0.00%
- `history` — dtype: `object` — missing(sample): 0.00%
- `service` — dtype: `object` — missing(sample): 0.00%
- `local_orig` — dtype: `bool` — missing(sample): 0.00%
- `local_resp` — dtype: `bool` — missing(sample): 0.00%
- `threat_actor_ttp_match` — dtype: `float64` — missing(sample): 0.00%
- `attack_chain_position` — dtype: `int64` — missing(sample): 0.00%
- `mac_src_oui` — dtype: `object` — missing(sample): 0.00%
- `wlan_bssid` — dtype: `object` — missing(sample): 96.00%
- `wlan_ssid` — dtype: `object` — missing(sample): 96.00%
- `vlan_id` — dtype: `float64` — missing(sample): 0.00%
- `ip_ttl` — dtype: `float64` — missing(sample): 0.00%
- `tcp_flags` — dtype: `object` — missing(sample): 5.00%
- `direction` — dtype: `object` — missing(sample): 0.00%
- `firmware_hash_mismatch` — dtype: `bool` — missing(sample): 0.00%
- `update_source_verification` — dtype: `object` — missing(sample): 92.20%
- `certificate_chain_anomaly` — dtype: `bool` — missing(sample): 0.00%
- `build_environment_compromise` — dtype: `bool` — missing(sample): 0.00%
- `dependency_confusion` — dtype: `bool` — missing(sample): 0.00%
- `model_accuracy_degradation` — dtype: `float64` — missing(sample): 53.50%
- `gradient_anomaly_score` — dtype: `float64` — missing(sample): 53.50%
- `federated_round_participation` — dtype: `bool` — missing(sample): 0.00%
- `inference_latency_increase` — dtype: `float64` — missing(sample): 53.50%
- `model_output_confidence` — dtype: `float64` — missing(sample): 53.50%
- `icmp_type` — dtype: `float64` — missing(sample): 99.10%
- `icmp_code` — dtype: `float64` — missing(sample): 99.10%
- `icmp_payload_size` — dtype: `float64` — missing(sample): 99.10%
- `icmp_packet_rate` — dtype: `float64` — missing(sample): 99.10%
- `icmp_sequence` — dtype: `float64` — missing(sample): 99.10%
- `icmp_identifier` — dtype: `float64` — missing(sample): 99.10%
- `tcp_syn_rate` — dtype: `float64` — missing(sample): 99.00%
- `tcp_window_size` — dtype: `float64` — missing(sample): 99.00%
- `tcp_options_length` — dtype: `float64` — missing(sample): 99.00%
- `tcp_connection_success_rate` — dtype: `float64` — missing(sample): 99.00%
- `tcp_rst_rate` — dtype: `float64` — missing(sample): 99.00%
- `tcp_retransmission_rate` — dtype: `float64` — missing(sample): 99.00%
- `wifi_deauth_rate` — dtype: `float64` — missing(sample): 98.60%
- `wifi_reason_code` — dtype: `float64` — missing(sample): 98.60%
- `wifi_target_broadcast` — dtype: `object` — missing(sample): 98.60%
- `wifi_frame_spoofing` — dtype: `object` — missing(sample): 98.60%
- `wifi_channel` — dtype: `float64` — missing(sample): 98.60%
- `wifi_signal_strength` — dtype: `float64` — missing(sample): 98.60%
- `arp_request_rate` — dtype: `float64` — missing(sample): 98.80%
- `arp_opcode` — dtype: `float64` — missing(sample): 98.80%
- `arp_gratuitous` — dtype: `object` — missing(sample): 98.80%
- `arp_mac_randomization` — dtype: `object` — missing(sample): 98.80%
- `arp_cache_timeout` — dtype: `float64` — missing(sample): 98.80%
- `arp_response_time` — dtype: `float64` — missing(sample): 98.80%
- `scan_ports_contacted` — dtype: `float64` — missing(sample): 97.70%
- `scan_rate_pps` — dtype: `float64` — missing(sample): 97.70%
- `scan_tcp_flags` — dtype: `object` — missing(sample): 97.70%
- `scan_response_analysis` — dtype: `object` — missing(sample): 97.70%
- `scan_timeout` — dtype: `float64` — missing(sample): 97.70%
- `scan_randomization` — dtype: `object` — missing(sample): 97.70%
- `is_failed_conn` — dtype: `int64` — missing(sample): 0.00%
- `is_external_src` — dtype: `int64` — missing(sample): 0.00%
- `is_external_dst` — dtype: `int64` — missing(sample): 0.00%
- `geolocation_risk_score` — dtype: `float64` — missing(sample): 0.00%
- `reputation_score` — dtype: `float64` — missing(sample): 0.00%
- `lateral_movement_indicator` — dtype: `bool` — missing(sample): 0.00%
- `signature_evasion_score` — dtype: `float64` — missing(sample): 0.00%
- `behavioral_anomaly_score` — dtype: `float64` — missing(sample): 0.00%
- `adversarial_techniques` — dtype: `float64` — missing(sample): 100.00%
- `is_adversarial` — dtype: `bool` — missing(sample): 0.00%

### SCADA/Industrial

- `scada_protocol` — dtype: `object` — missing(sample): 34.00%
- `scada_function_code` — dtype: `float64` — missing(sample): 34.00%
- `scada_packet_size` — dtype: `float64` — missing(sample): 34.00%
- `scada_response_time` — dtype: `float64` — missing(sample): 34.00%
- `scada_register_address` — dtype: `float64` — missing(sample): 34.00%
- `scada_unit_id` — dtype: `float64` — missing(sample): 34.00%
- `scada_transaction_id` — dtype: `float64` — missing(sample): 34.00%

### TLS/SSL

- `ssl_version` — dtype: `object` — missing(sample): 10.10%
- `ssl_cipher` — dtype: `object` — missing(sample): 10.10%
- `ssl_established` — dtype: `bool` — missing(sample): 0.00%
- `ssl_validation_status` — dtype: `object` — missing(sample): 10.10%
- `ssl_server_name` — dtype: `object` — missing(sample): 10.10%

### Target

- `label` — dtype: `int64` — missing(sample): 0.00%

### Temporal

- `hour_of_day` — dtype: `int64` — missing(sample): 0.00%
- `day_of_week` — dtype: `int64` — missing(sample): 0.00%
- `is_weekend` — dtype: `int64` — missing(sample): 0.00%
- `is_business_hours` — dtype: `int64` — missing(sample): 0.00%
