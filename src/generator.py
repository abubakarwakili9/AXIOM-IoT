# Complete Publication-Ready Enhanced AXIOM-IoT Generator

import os, json, hashlib, textwrap, warnings
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import pandas as pd
import random, re
from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple, Union
import ipaddress
from scipy import stats
import logging

# Configure logging for reproducibility tracking
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
warnings.filterwarnings('ignore', category=UserWarning)

# Optional PCAP support
try:
    from scapy.all import Ether, IP, TCP, UDP, Raw, wrpcap
    SCAPY_OK = True
except Exception:
    SCAPY_OK = False

print("Complete Publication-Ready AXIOM-IoT — Modern Threats + Adversarial Robustness + Attack Evolution")

# ================================================
# 1. ORIGINAL ATTACK TAXONOMY (From File 1)
# ================================================
@dataclass
class AttackPattern:
    name: str
    category: str
    stealth_level: float     # 0..1 (higher = subtler)
    complexity: str          # LOW/MEDIUM/HIGH
    target_protocols: List[str]

ATTACK_PATTERNS: Dict[str, AttackPattern] = {
    "mqtt_broker_flooding": AttackPattern("mqtt_broker_flooding","DDoS",0.6,"MEDIUM",["MQTT"]),
    "coap_amplification":   AttackPattern("coap_amplification","DDoS",0.7,"HIGH",["CoAP"]),
    "dns_tunneling_exfil":  AttackPattern("dns_tunneling_exfil","Data_Exfiltration",0.9,"HIGH",["DNS"]),
    "device_fingerprinting":AttackPattern("device_fingerprinting","Reconnaissance",0.95,"LOW",["HTTP","MQTT"]),
    "network_scanning":     AttackPattern("network_scanning","Reconnaissance",0.8,"LOW",["TCP","UDP"]),
    "mqtt_auth_bypass":     AttackPattern("mqtt_auth_bypass","Authentication_Bypass",0.85,"MEDIUM",["MQTT"]),
    "ssl_downgrade":        AttackPattern("ssl_downgrade","Protocol_Downgrade",0.9,"HIGH",["SSL","HTTPS"]),
    "firmware_extraction":  AttackPattern("firmware_extraction","Data_Exfiltration",0.9,"HIGH",["HTTP"]),
    "device_impersonation": AttackPattern("device_impersonation","Impersonation",0.95,"HIGH",["MQTT","CoAP"]),
}

# ================================================
# 2. COMPREHENSIVE ATTACK TAXONOMY (Traditional + Modern)
# ================================================
@dataclass
class ModernAttackPattern:
    name: str
    category: str
    stealth_level: float
    complexity: str
    target_protocols: List[str]
    evolution_stage: int  # 1-5, how evolved this attack is
    supply_chain_related: bool = False
    ai_ml_component: bool = False
    critical_infrastructure: bool = False
    traditional_network: bool = False

# Traditional Network Attack Patterns
TRADITIONAL_NETWORK_ATTACKS: Dict[str, ModernAttackPattern] = {
    # Network Layer DDoS
    "icmp_flood": ModernAttackPattern(
        "icmp_flood", "Traditional_DDoS", 0.3, "LOW",
        ["ICMP"], 1, traditional_network=True
    ),
    "tcp_syn_flood": ModernAttackPattern(
        "tcp_syn_flood", "Traditional_DDoS", 0.4, "MEDIUM",
        ["TCP"], 2, traditional_network=True
    ),
    "udp_flood": ModernAttackPattern(
        "udp_flood", "Traditional_DDoS", 0.35, "LOW",
        ["UDP"], 1, traditional_network=True
    ),
    
    # WiFi Layer Attacks
    "wifi_deauthentication": ModernAttackPattern(
        "wifi_deauthentication", "WiFi_Layer", 0.6, "MEDIUM",
        ["WiFi"], 2, traditional_network=True
    ),
    "beacon_flooding": ModernAttackPattern(
        "beacon_flooding", "WiFi_Layer", 0.55, "MEDIUM",
        ["WiFi"], 2, traditional_network=True
    ),
    "evil_twin_ap": ModernAttackPattern(
        "evil_twin_ap", "WiFi_Layer", 0.8, "HIGH",
        ["WiFi"], 3, traditional_network=True
    ),
    
    # Protocol Exploitation
    "arp_spoofing": ModernAttackPattern(
        "arp_spoofing", "Protocol_Exploitation", 0.7, "MEDIUM",
        ["ARP"], 2, traditional_network=True
    ),
    "dhcp_starvation": ModernAttackPattern(
        "dhcp_starvation", "Protocol_Exploitation", 0.6, "MEDIUM",
        ["DHCP"], 2, traditional_network=True
    ),
    "dns_cache_poisoning": ModernAttackPattern(
        "dns_cache_poisoning", "Protocol_Exploitation", 0.85, "HIGH",
        ["DNS"], 3, traditional_network=True
    ),
    
    # Port and Service Attacks
    "port_scanning": ModernAttackPattern(
        "port_scanning", "Reconnaissance", 0.4, "LOW",
        ["TCP", "UDP"], 1, traditional_network=True
    ),
    "service_enumeration": ModernAttackPattern(
        "service_enumeration", "Reconnaissance", 0.5, "LOW",
        ["TCP"], 1, traditional_network=True
    ),
    "vulnerability_scanning": ModernAttackPattern(
        "vulnerability_scanning", "Reconnaissance", 0.6, "MEDIUM",
        ["TCP", "UDP"], 2, traditional_network=True
    ),
    
    # Application Layer Traditional
    "http_flood": ModernAttackPattern(
        "http_flood", "Traditional_DDoS", 0.5, "MEDIUM",
        ["HTTP"], 2, traditional_network=True
    ),
    "slowloris": ModernAttackPattern(
        "slowloris", "Traditional_DDoS", 0.8, "HIGH",
        ["HTTP"], 3, traditional_network=True
    ),
    "sql_injection_scanning": ModernAttackPattern(
        "sql_injection_scanning", "Web_Application", 0.7, "MEDIUM",
        ["HTTP"], 2, traditional_network=True
    )
}

# Modern IoT Attack Patterns
MODERN_ATTACK_PATTERNS: Dict[str, ModernAttackPattern] = {
    # Supply Chain Attacks
    "firmware_backdoor_injection": ModernAttackPattern(
        "firmware_backdoor_injection", "Supply_Chain", 0.95, "HIGH", 
        ["HTTP", "MQTT"], 4, supply_chain_related=True
    ),
    "update_mechanism_hijacking": ModernAttackPattern(
        "update_mechanism_hijacking", "Supply_Chain", 0.90, "HIGH",
        ["HTTPS", "HTTP"], 3, supply_chain_related=True
    ),
    "sdk_poisoning": ModernAttackPattern(
        "sdk_poisoning", "Supply_Chain", 0.98, "HIGH",
        ["HTTP", "MQTT", "CoAP"], 5, supply_chain_related=True
    ),
    
    # Zero-day IoT Botnet Behaviors
    "adaptive_c2_rotation": ModernAttackPattern(
        "adaptive_c2_rotation", "Botnet", 0.85, "HIGH",
        ["HTTP", "DNS", "MQTT"], 4
    ),
    "distributed_scanning_coordination": ModernAttackPattern(
        "distributed_scanning_coordination", "Botnet", 0.80, "MEDIUM",
        ["TCP", "UDP"], 3
    ),
    "polymorphic_payload_delivery": ModernAttackPattern(
        "polymorphic_payload_delivery", "Botnet", 0.88, "HIGH",
        ["HTTP", "MQTT"], 4
    ),
    
    # AI/ML Edge Attacks
    "federated_learning_poisoning": ModernAttackPattern(
        "federated_learning_poisoning", "AI_ML_Attack", 0.92, "HIGH",
        ["HTTP", "MQTT"], 5, ai_ml_component=True
    ),
    "model_inversion_attack": ModernAttackPattern(
        "model_inversion_attack", "AI_ML_Attack", 0.94, "HIGH",
        ["HTTP"], 4, ai_ml_component=True
    ),
    "edge_inference_manipulation": ModernAttackPattern(
        "edge_inference_manipulation", "AI_ML_Attack", 0.87, "MEDIUM",
        ["MQTT", "CoAP"], 3, ai_ml_component=True
    ),
    
    # Critical Infrastructure
    "scada_protocol_fuzzing": ModernAttackPattern(
        "scada_protocol_fuzzing", "Critical_Infrastructure", 0.75, "HIGH",
        ["Modbus", "DNP3"], 2, critical_infrastructure=True
    ),
    "industrial_network_segmentation_bypass": ModernAttackPattern(
        "industrial_network_segmentation_bypass", "Critical_Infrastructure", 0.88, "HIGH",
        ["Ethernet/IP", "Profinet"], 3, critical_infrastructure=True
    ),
    "hmi_session_hijacking": ModernAttackPattern(
        "hmi_session_hijacking", "Critical_Infrastructure", 0.82, "MEDIUM",
        ["HTTP", "VNC"], 3, critical_infrastructure=True
    )
}

# Combine all attack patterns
ALL_ATTACK_PATTERNS = {**ATTACK_PATTERNS, **TRADITIONAL_NETWORK_ATTACKS, **MODERN_ATTACK_PATTERNS}

# ================================================
# 3. ADVERSARIAL ATTACK GENERATOR
# ================================================
class AdversarialAttackGenerator:
    """Generates adversarial examples to test model robustness"""
    
    def __init__(self, base_generator, rng=None):
        self.base_gen = base_generator
        self.rng = rng or np.random.default_rng(42)
        self.perturbation_strategies = [
            self._feature_noise_injection,
            self._boundary_manipulation,
            self._temporal_shifting,
            self._protocol_morphing,
            self._traffic_camouflage
        ]
    
    def _feature_noise_injection(self, sample: Dict, intensity: float = 0.3) -> Dict:
        """Add adversarial noise to network features"""
        adv_sample = sample.copy()
        
        # Target multiple features with controlled perturbations
        noise_targets = ["bytes_per_second", "pkts_per_second", "duration", "orig_bytes", "resp_bytes", "orig_pkts", "resp_pkts"]
        for feat in noise_targets:
            if feat in adv_sample:
                base_val = adv_sample[feat]
                noise = self.rng.normal(0, base_val * intensity)
                adv_sample[feat] = max(0.001, base_val + noise)
        
        return adv_sample
    
    def _boundary_manipulation(self, sample: Dict, target_class: int) -> Dict:
        """Manipulate features to push toward decision boundary"""
        adv_sample = sample.copy()
        
        if target_class == 0:  # Make attack look benign
            # Reduce suspicious patterns
            adv_sample["orig_pkts"] *= self.rng.uniform(0.3, 0.7)
            adv_sample["orig_bytes"] *= self.rng.uniform(0.2, 0.6)
            adv_sample["resp_pkts"] *= self.rng.uniform(0.9, 1.1)
            adv_sample["resp_bytes"] *= self.rng.uniform(0.95, 1.05)
            
            # Normalize protocol features
            if "mqtt_message_rate" in adv_sample:
                adv_sample["mqtt_message_rate"] = self.rng.uniform(1, 10)
            if "mqtt_payload_size" in adv_sample:
                adv_sample["mqtt_payload_size"] = self.rng.uniform(20, 100)
            if "duration" in adv_sample:
                adv_sample["duration"] = self.rng.uniform(0.5, 5.0)
                
            # Force normal connection states
            if "conn_state" in adv_sample:
                adv_sample["conn_state"] = "SF"
            
        else:  # Make benign look suspicious
            # Controlled amplification
            adv_sample["orig_pkts"] *= self.rng.uniform(2.0, 8.0)
            adv_sample["orig_bytes"] *= self.rng.uniform(3.0, 12.0)
            
            # Add suspicious patterns
            if "mqtt_message_rate" in adv_sample:
                adv_sample["mqtt_message_rate"] = self.rng.uniform(25, 100)
            if "duration" in adv_sample:
                adv_sample["duration"] = self.rng.uniform(0.01, 0.5)
        
        return adv_sample
    
    def _temporal_shifting(self, sample: Dict) -> Dict:
        """Shift timing patterns to evade time-based detection"""
        adv_sample = sample.copy()
        
        if "duration" in adv_sample:
            shift = self.rng.uniform(0.8, 1.2)
            adv_sample["duration"] *= shift
            
        # Recalculate dependent features
        if all(k in adv_sample for k in ["orig_bytes", "resp_bytes", "duration"]):
            total_bytes = adv_sample["orig_bytes"] + adv_sample["resp_bytes"]
            adv_sample["bytes_per_second"] = total_bytes / max(0.001, adv_sample["duration"])
        
        return adv_sample
    
    def _protocol_morphing(self, sample: Dict) -> Dict:
        """Protocol feature manipulation"""
        adv_sample = sample.copy()
        
        if "mqtt_qos" in adv_sample:
            adv_sample["mqtt_qos"] = float(self.rng.choice([0.0, 1.0, 2.0]))
        
        if "mqtt_topic_length" in adv_sample and adv_sample["label"] == 1:
            adv_sample["mqtt_topic_length"] = self.rng.uniform(8, 35)
            
        if "dns_query_length" in adv_sample and adv_sample["label"] == 1:
            adv_sample["dns_query_length"] = self.rng.uniform(10, 25)
        
        if "conn_state" in adv_sample and adv_sample["label"] == 1:
            adv_sample["conn_state"] = self.rng.choice(["SF", "S1"])
        
        return adv_sample
    
    def _traffic_camouflage(self, sample: Dict) -> Dict:
        """Camouflage malicious traffic as legitimate protocols"""
        adv_sample = sample.copy()
        
        if adv_sample.get("label") == 1:
            # Mimic legitimate traffic patterns
            legit_ports = [80, 443, 53, 123, 993, 1883, 5683]
            if "dst_port" in adv_sample:
                adv_sample["dst_port"] = float(self.rng.choice(legit_ports))
            
            # Adjust packet characteristics to match port
            if adv_sample.get("dst_port") == 53:  # DNS
                adv_sample["orig_bytes"] = min(adv_sample.get("orig_bytes", 150), 150)
                adv_sample["orig_pkts"] = min(adv_sample.get("orig_pkts", 3), 3)
                adv_sample["resp_bytes"] = min(adv_sample.get("resp_bytes", 300), 300)
                adv_sample["duration"] = min(adv_sample.get("duration", 0.5), 0.5)
            elif adv_sample.get("dst_port") in [80, 443]:  # HTTP/HTTPS
                adv_sample["orig_bytes"] = self.rng.uniform(300, 2000)
                adv_sample["resp_bytes"] = self.rng.uniform(1000, 8000)
                adv_sample["orig_pkts"] = float(self.rng.integers(3, 15))
                adv_sample["resp_pkts"] = float(self.rng.integers(5, 20))
            elif adv_sample.get("dst_port") == 1883:  # MQTT
                adv_sample["orig_bytes"] = self.rng.uniform(50, 400)
                adv_sample["resp_bytes"] = self.rng.uniform(20, 200)
                adv_sample["orig_pkts"] = float(self.rng.integers(1, 8))
                
            # Normalize timing patterns
            if "bytes_per_second" in adv_sample:
                adv_sample["bytes_per_second"] = (adv_sample["orig_bytes"] + adv_sample["resp_bytes"]) / max(0.001, adv_sample["duration"])
            if "pkts_per_second" in adv_sample:
                adv_sample["pkts_per_second"] = (adv_sample["orig_pkts"] + adv_sample["resp_pkts"]) / max(0.001, adv_sample["duration"])
        
        return adv_sample
    
    def generate_adversarial_samples(self, base_samples: List[Dict], 
                                   num_variants: int = 3) -> List[Dict]:
        """Generate adversarial variants of base samples"""
        adversarial_samples = []
        
        for sample in base_samples:
            for _ in range(num_variants):
                # Apply random combination of perturbation strategies
                adv_sample = sample.copy()
                num_strategies = self.rng.integers(1, 4)
                strategies = self.rng.choice(self.perturbation_strategies, num_strategies, replace=False)
                
                for strategy in strategies:
                    if strategy == self._boundary_manipulation:
                        # Flip target for boundary manipulation
                        target = 1 - sample.get("label", 0)
                        adv_sample = strategy(adv_sample, target)
                    else:
                        adv_sample = strategy(adv_sample)
                
                # Mark as adversarial
                adv_sample["is_adversarial"] = True
                adv_sample["adversarial_techniques"] = [s.__name__ for s in strategies]
                
                adversarial_samples.append(adv_sample)
        
        return adversarial_samples

# ================================================
# 4. ATTACK EVOLUTION SIMULATOR
# ================================================
class AttackEvolutionSimulator:
    """Simulates how attacks evolve over time"""
    
    def __init__(self, rng=None):
        self.rng = rng or np.random.default_rng(42)
        self.evolution_stages = {
            1: {"sophistication": 0.2, "stealth": 0.3, "adaptability": 0.1},
            2: {"sophistication": 0.4, "stealth": 0.5, "adaptability": 0.3},
            3: {"sophistication": 0.6, "stealth": 0.7, "adaptability": 0.5},
            4: {"sophistication": 0.8, "stealth": 0.85, "adaptability": 0.7},
            5: {"sophistication": 0.95, "stealth": 0.95, "adaptability": 0.9}
        }
    
    def evolve_attack_pattern(self, base_attack: ModernAttackPattern, 
                            time_elapsed_days: int) -> ModernAttackPattern:
        """Evolve an attack pattern based on time and learning"""
        
        # Evolution rate based on complexity and time
        base_evolution_rate = {"LOW": 0.1, "MEDIUM": 0.2, "HIGH": 0.3}[base_attack.complexity]
        evolution_factor = min(1.0, (time_elapsed_days / 365) * base_evolution_rate)
        
        new_stage = min(5, base_attack.evolution_stage + int(evolution_factor * 2))
        new_stealth = min(0.99, base_attack.stealth_level + evolution_factor * 0.2)
        
        evolved_attack = ModernAttackPattern(
            name=f"{base_attack.name}_evolved_v{new_stage}",
            category=base_attack.category,
            stealth_level=new_stealth,
            complexity=base_attack.complexity,
            target_protocols=base_attack.target_protocols,
            evolution_stage=new_stage,
            supply_chain_related=base_attack.supply_chain_related,
            ai_ml_component=base_attack.ai_ml_component,
            critical_infrastructure=base_attack.critical_infrastructure
        )
        
        return evolved_attack

# ================================================
# 5. CRITICAL INFRASTRUCTURE GENERATOR
# ================================================
class CriticalInfrastructureGenerator:
    """Generate realistic critical infrastructure IoT traffic"""
    
    def __init__(self, rng=None):
        self.rng = rng or np.random.default_rng(42)
        self.scada_protocols = {
            "Modbus": {"ports": [502], "packet_sizes": (8, 256), "response_times": (0.01, 0.1)},
            "DNP3": {"ports": [20000], "packet_sizes": (10, 292), "response_times": (0.02, 0.15)},
            "Ethernet/IP": {"ports": [44818], "packet_sizes": (24, 1500), "response_times": (0.005, 0.05)},
            "Profinet": {"ports": [34962, 34963], "packet_sizes": (64, 1518), "response_times": (0.001, 0.01)},
            "IEC61850": {"ports": [102], "packet_sizes": (12, 300), "response_times": (0.02, 0.08)}
        }
        
        self.industrial_devices = [
            "plc_controller", "hmi_station", "scada_server", "rtu_unit",
            "smart_grid_meter", "substation_controller", "process_historian",
            "safety_instrumented_system", "distributed_control_system"
        ]
    
    def generate_scada_traffic(self, protocol: str, is_attack: bool = False) -> Dict:
        """Generate realistic SCADA protocol traffic"""
        proto_info = self.scada_protocols[protocol]
        
        # Base characteristics
        packet_size_range = proto_info["packet_sizes"]
        response_time_range = proto_info["response_times"]
        
        if is_attack:
            # Attacks often have anomalous characteristics
            packet_size = self.rng.integers(packet_size_range[1], packet_size_range[1] * 3)
            response_time = self.rng.uniform(response_time_range[1], response_time_range[1] * 5)
            function_code = self.rng.integers(128, 255)  # Invalid function codes
        else:
            packet_size = self.rng.integers(*packet_size_range)
            response_time = self.rng.uniform(*response_time_range)
            function_code = self.rng.integers(1, 127)  # Valid function codes
        
        return {
            "scada_protocol": protocol,
            "scada_function_code": function_code,
            "scada_packet_size": packet_size,
            "scada_response_time": response_time,
            "scada_register_address": self.rng.integers(0, 65535),
            "scada_unit_id": self.rng.integers(1, 247),
            "scada_transaction_id": self.rng.integers(1, 65535)
        }

class TraditionalNetworkGenerator:
    """Generate realistic traditional network attack traffic"""
    
    def __init__(self, rng=None):
        self.rng = rng or np.random.default_rng(42)
        self.traditional_protocols = {
            "ICMP": {"types": [0, 3, 8, 11], "codes": [0, 1, 3], "sizes": (28, 1500)},
            "ARP": {"opcodes": [1, 2], "sizes": (28, 60)},
            "DHCP": {"message_types": [1, 2, 3, 4, 5], "sizes": (300, 1500)},
            "TCP": {"flags": ["S", "SA", "A", "F", "R", "P"], "window_sizes": (512, 65535)},
            "UDP": {"common_ports": [53, 67, 68, 123, 161, 514], "sizes": (8, 1472)}
        }
        
        self.wifi_attack_characteristics = {
            "deauth_patterns": {"reason_codes": [1, 2, 3, 4, 6, 7], "frequency": (1, 100)},
            "beacon_flood": {"ssid_lengths": (1, 32), "beacon_interval": (100, 1024)},
            "evil_twin": {"signal_strength": (-30, -70), "channel_overlap": True}
        }
    
    def generate_icmp_flood(self, is_attack: bool = True) -> Dict:
        """Generate ICMP flood attack characteristics"""
        if is_attack:
            packet_rate = self.rng.uniform(100, 2000)
            icmp_type = 8  # Echo request
            icmp_code = 0
            payload_size = self.rng.choice([56, 1472, 8192])
        else:
            packet_rate = self.rng.uniform(0.1, 5)
            icmp_type = self.rng.choice([0, 3, 8, 11])
            icmp_code = self.rng.choice([0, 1, 3])
            payload_size = self.rng.integers(28, 84)
        
        return {
            "icmp_type": icmp_type,
            "icmp_code": icmp_code,
            "icmp_payload_size": payload_size,
            "icmp_packet_rate": packet_rate,
            "icmp_sequence": self.rng.integers(0, 65535),
            "icmp_identifier": self.rng.integers(0, 65535)
        }
    
    def generate_tcp_syn_flood(self, is_attack: bool = True) -> Dict:
        """Generate TCP SYN flood attack characteristics"""
        if is_attack:
            syn_rate = self.rng.uniform(500, 5000)
            window_size = self.rng.choice([0, 512, 1024])
            tcp_options_len = self.rng.integers(0, 40)
            connection_success_rate = self.rng.uniform(0.0, 0.1)
        else:
            syn_rate = self.rng.uniform(1, 50)
            window_size = self.rng.integers(8192, 65535)
            tcp_options_len = self.rng.integers(12, 24)
            connection_success_rate = self.rng.uniform(0.7, 0.95)
        
        return {
            "tcp_syn_rate": syn_rate,
            "tcp_window_size": window_size,
            "tcp_options_length": tcp_options_len,
            "tcp_connection_success_rate": connection_success_rate,
            "tcp_rst_rate": self.rng.uniform(0, syn_rate * 0.3),
            "tcp_retransmission_rate": self.rng.uniform(0.01, 0.1)
        }
    
    def generate_wifi_deauth(self, is_attack: bool = True) -> Dict:
        """Generate WiFi deauthentication attack characteristics"""
        if is_attack:
            deauth_rate = self.rng.uniform(10, 500)
            reason_code = self.rng.choice([1, 2, 3, 4, 6, 7])
            target_broadcast = self.rng.choice([True, False])
            frame_spoofing = True
        else:
            deauth_rate = self.rng.uniform(0.01, 1)
            reason_code = self.rng.choice([1, 3, 8])
            target_broadcast = False
            frame_spoofing = False
        
        return {
            "wifi_deauth_rate": deauth_rate,
            "wifi_reason_code": reason_code,
            "wifi_target_broadcast": target_broadcast,
            "wifi_frame_spoofing": frame_spoofing,
            "wifi_channel": self.rng.integers(1, 13),
            "wifi_signal_strength": self.rng.integers(-80, -20)
        }
    
    def generate_arp_spoofing(self, is_attack: bool = True) -> Dict:
        """Generate ARP spoofing attack characteristics"""
        if is_attack:
            arp_rate = self.rng.uniform(5, 100)
            opcode = 2  # ARP reply
            gratuitous = True
            mac_randomization = self.rng.choice([True, False])
        else:
            arp_rate = self.rng.uniform(0.1, 2)
            opcode = self.rng.choice([1, 2])
            gratuitous = False
            mac_randomization = False
        
        return {
            "arp_request_rate": arp_rate,
            "arp_opcode": opcode,
            "arp_gratuitous": gratuitous,
            "arp_mac_randomization": mac_randomization,
            "arp_cache_timeout": self.rng.uniform(60, 3600),
            "arp_response_time": self.rng.uniform(0.001, 0.1)
        }
    
    def generate_port_scan(self, is_attack: bool = True) -> Dict:
        """Generate port scanning characteristics"""
        if is_attack:
            ports_scanned = self.rng.integers(100, 65535)
            scan_rate = self.rng.uniform(10, 1000)
            tcp_flags = self.rng.choice(["S", "F", "X", "N"])
            response_analysis = True
        else:
            ports_scanned = self.rng.integers(1, 10)
            scan_rate = self.rng.uniform(0.1, 5)
            tcp_flags = "S"
            response_analysis = False
        
        return {
            "scan_ports_contacted": ports_scanned,
            "scan_rate_pps": scan_rate,
            "scan_tcp_flags": tcp_flags,
            "scan_response_analysis": response_analysis,
            "scan_timeout": self.rng.uniform(1, 30),
            "scan_randomization": self.rng.choice([True, False])
        }

# ================================================
# 6. ENHANCED REALISTIC TRAFFIC GENERATOR (Based on File 1)
# ================================================
class EnhancedRealisticTrafficGenerator:
    def __init__(self, rng=None):
        self.rng = rng or np.random.default_rng(42)
        # Complete IoT devices from original
        self.iot_devices = {
            "smart_camera": {"protocols": ["HTTP", "MQTT"], "data_volume": "high"},
            "smart_bulb": {"protocols": ["MQTT", "CoAP"], "data_volume": "low"},
            "smart_thermostat": {"protocols": ["MQTT", "HTTP"], "data_volume": "medium"},
            "door_sensor": {"protocols": ["MQTT", "CoAP"], "data_volume": "low"},
            "industrial_sensor": {"protocols": ["MQTT", "Modbus"], "data_volume": "medium"},
            "smart_meter": {"protocols": ["HTTP", "MQTT"], "data_volume": "high"},
            "security_system": {"protocols": ["HTTP", "MQTT"], "data_volume": "high"},
            "environmental_monitor": {"protocols": ["MQTT", "CoAP"], "data_volume": "low"},
            # Enhanced devices
            "edge_ai_node": {"protocols": ["HTTP", "MQTT"], "data_volume": "high"},
            "scada_controller": {"protocols": ["Modbus", "DNP3"], "data_volume": "medium"},
            "manufacturing_robot": {"protocols": ["Ethernet/IP", "Profinet"], "data_volume": "high"},
            # Traditional network infrastructure devices
            "router": {"protocols": ["ICMP", "TCP", "UDP"], "data_volume": "medium"},
            "switch": {"protocols": ["ARP", "TCP"], "data_volume": "low"},
            "access_point": {"protocols": ["WiFi", "HTTP"], "data_volume": "medium"},
            "dhcp_server": {"protocols": ["DHCP", "UDP"], "data_volume": "low"},
            "dns_server": {"protocols": ["DNS", "UDP"], "data_volume": "medium"},
            "web_server": {"protocols": ["HTTP", "HTTPS"], "data_volume": "high"}
        }
        
        self.internal_subnets = [
            "192.168.1.0/24", "192.168.100.0/24", "10.0.0.0/24", "172.16.0.0/24"
        ]
        
        # Expanded realistic ports for traditional attacks
        self.realistic_ports = {
            "MQTT": {"standard":[1883,8883],
                     "nonstandard": list(range(1884,1890))+list(range(8884,8890))+[18830],
                     "ephemeral": list(range(32768,65536))},
            "HTTP": {"standard":[80,8080],
                     "nonstandard":[8000,8008,8888,9000,3000,4000,5000],
                     "ephemeral": list(range(32768,65536))},
            "CoAP": {"standard":[5683,5684],
                     "nonstandard":[5685,5686,5687],
                     "ephemeral": list(range(32768,65536))},
            "HTTPS":{"standard":[443,8443],
                     "nonstandard":[9443,10443],
                     "ephemeral": list(range(32768,65536))},
            "Modbus": {"standard":[502], "nonstandard":[503,504], "ephemeral": list(range(32768,65536))},
            "DNP3": {"standard":[20000], "nonstandard":[20001,20002], "ephemeral": list(range(32768,65536))},
            # Traditional protocol ports
            "ICMP": {"standard":[0], "nonstandard":[], "ephemeral":[]},
            "TCP": {"standard":[22,23,25,53,80,110,143,443,993,995], "nonstandard":[], "ephemeral": list(range(32768,65536))},
            "UDP": {"standard":[53,67,68,123,161,514,1812,1813], "nonstandard":[], "ephemeral": list(range(32768,65536))},
            "DNS": {"standard":[53], "nonstandard":[5353], "ephemeral": list(range(32768,65536))},
            "DHCP": {"standard":[67,68], "nonstandard":[], "ephemeral":[]},
            "ARP": {"standard":[0], "nonstandard":[], "ephemeral":[]},
            "WiFi": {"standard":[0], "nonstandard":[], "ephemeral":[]}
        }
        
        self.known_ouis = ["00:1A:79","3C:5A:B4","00:16:6C","F0:27:2D","BC:92:6B","24:6F:28"]
        
        # Enhanced components
        self.adversarial_gen = AdversarialAttackGenerator(self, self.rng)
        self.evolution_sim = AttackEvolutionSimulator(self.rng)
        self.critical_infra_gen = CriticalInfrastructureGenerator(self.rng)
        self.traditional_net_gen = TraditionalNetworkGenerator(self.rng)

    def _realistic_ip(self, internal=True):
        if internal:
            net = ipaddress.ip_network(self.rng.choice(self.internal_subnets))
            return str(self.rng.choice(list(net.hosts())))
        while True:
            ip = f"{self.rng.integers(1,224)}.{self.rng.integers(0,256)}.{self.rng.integers(0,256)}.{self.rng.integers(1,255)}"
            if not ipaddress.ip_address(ip).is_private:
                return ip

    def _realistic_port(self, service, is_dst=True):
        if not is_dst:
            return self.rng.integers(32768,65536)
        info = self.realistic_ports.get(service, None)
        if not info:
            return self.rng.integers(1024,65536)
        
        if service in ["ICMP", "ARP", "WiFi"]:
            return 0
            
        bucket = self.rng.choice(["standard","nonstandard","ephemeral"], p=[0.6, 0.25, 0.15])
        
        if not info[bucket]:
            if info["standard"]:
                return self.rng.choice(info["standard"])
            elif info["ephemeral"]:
                return self.rng.choice(info["ephemeral"])
            else:
                return self.rng.integers(1024,65536)
                
        return self.rng.choice(info[bucket])

    def _realistic_packet_counts(self, volume_mult=1.0, is_attack=False, stealth=0.5):
        if is_attack and self.rng.random() > stealth:
            base_o = max(1, int(self.rng.lognormal(2.0, 1.0)*volume_mult))
            base_r = max(0, int(self.rng.lognormal(0.6, 1.6)*volume_mult))
        else:
            base_o = max(1, int(self.rng.lognormal(1.6, 1.4)*volume_mult))
            base_r = max(0, int(self.rng.lognormal(1.2, 1.5)*volume_mult))
        o = max(1, int(base_o*self.rng.uniform(0.7,1.3)))
        r = max(0, int(base_r*self.rng.uniform(0.5,1.5)))
        return o, r

    def _conn_state(self, proto, is_attack=False, attack_type=""):
        p = proto.upper()
        if p == "TCP":
            if is_attack and attack_type in {"network_scanning","device_fingerprinting"}:
                return self.rng.choice(["REJ","S0","S1","SF"], p=[0.3, 0.25, 0.25, 0.2])
            if is_attack and "flood" in attack_type:
                return self.rng.choice(["S0","S1","SF"], p=[0.4, 0.3, 0.3])
            return self.rng.choice(["SF","S1","S2","S0"], p=[0.7, 0.15, 0.1, 0.05])
        if p == "UDP":
            return self.rng.choice(["SF","S0"], p=[0.85, 0.15])
        return "SF"

    def _history_for(self, conn_state, proto):
        if proto.upper() == "TCP":
            if conn_state == "SF":  return self.rng.choice(["ShADadFf","ShADadfF","ShAdfF"])
            if conn_state == "REJ": return "ShR"
            if conn_state == "S0":  return "Sh"
            return "ShAD"
        return "Dd"

    def _service_for(self, dst_port, proto):
        lut = {80:"http", 443:"https", 8080:"http", 8443:"https", 53:"dns",
               1883:"mqtt", 8883:"mqtt", 5683:"coap", 5684:"coaps", 502:"modbus",
               22:"ssh", 21:"ftp", 25:"smtp", 110:"pop3", 143:"imap", 161:"snmp", 
               123:"ntp", 69:"tftp", 20000:"dnp3"}
        return lut.get(dst_port, "-")

    def _dns_features(self, is_attack=False, a_type=""):
        doms = ["firmware.vendor.com","update.smartdevice.io","api.iot-platform.net",
                "mqtt.cloud-provider.com","device.home-automation.org","config.device.local"]
        if is_attack and a_type=="dns_tunneling_exfil" and self.rng.random()<0.5:
            rand = ''.join(self.rng.choice(list('0123456789abcdef'), size=self.rng.integers(16,36)))
            q = f"{rand}.{self.rng.choice(['update','api'])}.{self.rng.choice(['vendor.com','device.io'])}"
            qtype = self.rng.choice(["TXT","A"])
            rcode = 0.0
        else:
            q = self.rng.choice(doms)
            qtype = self.rng.choice(["A","AAAA","PTR","TXT"])
            rcode = self.rng.choice([0.0,3.0], p=[0.9, 0.1])
        return {
            "dns_query": q, "dns_qtype": qtype, "dns_rcode": rcode,
            "dns_AA": bool(self.rng.integers(0,2)), "dns_TC": False,
            "dns_RD": True, "dns_RA": True, "dns_query_length": len(q)
        }

    def _ssl_features(self, is_attack=False, a_type=""):
        if is_attack and a_type=="ssl_downgrade" and self.rng.random()<0.4:
            return {
                "ssl_version": self.rng.choice(["TLSv11","TLSv12"]),
                "ssl_cipher": self.rng.choice(["TLS_RSA_WITH_3DES_EDE_CBC_SHA",
                                             "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256"]),
                "ssl_established": bool(self.rng.integers(0,2)),
                "ssl_validation_status": self.rng.choice(["ok","unable to get local issuer certificate"]),
                "ssl_server_name": f"device{self.rng.integers(1000,10000)}.iot.com"
            }
        return {
            "ssl_version": self.rng.choice(["TLSv12","TLSv13","TLSv11"], p=[0.6, 0.35, 0.05]),
            "ssl_cipher": self.rng.choice(["TLS_AES_256_GCM_SHA384",
                                         "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256"]),
            "ssl_established": self.rng.choice([True,False], p=[0.9, 0.1]),
            "ssl_validation_status": self.rng.choice(["ok","unable to get local issuer certificate"], p=[0.85, 0.15]),
            "ssl_server_name": f"device{self.rng.integers(1000,10000)}.iot.com"
        }

    def _mqtt_features(self, is_attack=False, a_type=""):
        nr = {"topic_len":(8,50),"pay":(20,400),"qos":[0,1,2],"rate":(1,25)}
        if is_attack and a_type=="mqtt_broker_flooding":
            if self.rng.random()<0.5:
                return {"mqtt_topic_length": self.rng.integers(*nr["topic_len"]),
                        "mqtt_payload_size": self.rng.integers(*nr["pay"]),
                        "mqtt_qos": float(self.rng.choice(nr["qos"], p=[0.6, 0.3, 0.1])),
                        "mqtt_message_rate": self.rng.integers(*nr["rate"])}
            else:
                return {"mqtt_topic_length": self.rng.integers(30,80),
                        "mqtt_payload_size": self.rng.integers(5,140),
                        "mqtt_qos": float(self.rng.choice([0,1,2])),
                        "mqtt_message_rate": self.rng.integers(18,70)}
        if is_attack and a_type=="mqtt_auth_bypass":
            if self.rng.random()<0.8:
                return {"mqtt_topic_length": self.rng.integers(*nr["topic_len"]),
                        "mqtt_payload_size": self.rng.integers(*nr["pay"]),
                        "mqtt_qos": float(self.rng.choice(nr["qos"], p=[0.6, 0.3, 0.1])),
                        "mqtt_message_rate": self.rng.integers(*nr["rate"])}
            return {"mqtt_topic_length": self.rng.integers(15,35),
                    "mqtt_payload_size": self.rng.integers(50,250),
                    "mqtt_qos": float(self.rng.choice([0,1])),
                    "mqtt_message_rate": self.rng.integers(6,18)}
        # normal
        return {"mqtt_topic_length": self.rng.integers(*nr["topic_len"]),
                "mqtt_payload_size": self.rng.integers(*nr["pay"]),
                "mqtt_qos": float(self.rng.choice(nr["qos"], p=[0.6, 0.3, 0.1])),
                "mqtt_message_rate": self.rng.integers(*nr["rate"])}

    def _b03_extras(self, proto, src_private=True, dst_private=True):
        direction = "internal→internal"
        if src_private and not dst_private: direction = "internal→external"
        elif (not src_private) and dst_private: direction = "external→internal"
        elif (not src_private) and (not dst_private): direction = "external→external"
        ttl = int(np.clip(int(self.rng.normal(64, 15)), 1, 255))
        return {
            "mac_src_oui": self.rng.choice(self.known_ouis),
            "wlan_bssid": "",
            "wlan_ssid": "",
            "vlan_id": self.rng.choice([0,10,20,30,100], p=[0.7, 0.1, 0.1, 0.05, 0.05]),
            "ip_ttl": ttl,
            "tcp_flags": self.rng.choice(["S","SA","PA","FA","R",""], p=[0.25, 0.2, 0.25, 0.15, 0.1, 0.05]),
            "direction": direction
        }

    def generate_benign(self):
        device = self.rng.choice(list(self.iot_devices.keys()))
        protocol = self.rng.choice(self.iot_devices[device]["protocols"])
        src_ip = self._realistic_ip(internal=True)
        dst_ip = self._realistic_ip(internal=(self.rng.random()<0.3))
        src_priv = ipaddress.ip_address(src_ip).is_private
        dst_priv = ipaddress.ip_address(dst_ip).is_private
        dst_port = self._realistic_port(protocol, True)
        src_port = self._realistic_port(protocol, False)
        conn_state = self._conn_state(protocol, False)
        history = self._history_for(conn_state, protocol)
        service = self._service_for(dst_port, protocol)

        vol_mult = {"low":0.5,"medium":1.0,"high":2.0}[self.iot_devices[device]["data_volume"]]
        o_pkts, r_pkts = self._realistic_packet_counts(vol_mult, is_attack=False)
        duration = max(0.001, float(self.rng.lognormal(1.0, 1.4)) * vol_mult)
        avg_sz = self.rng.uniform(40, 800)
        o_bytes = int(o_pkts*avg_sz*self.rng.uniform(0.5,2.0))
        r_bytes = int(r_pkts*avg_sz*self.rng.uniform(0.3,2.5))

        ts = datetime.now() - timedelta(
            days=int(self.rng.integers(0, 31)),
            hours=int(self.rng.integers(0, 24)),
            minutes=int(self.rng.integers(0, 60)),
        )
        
        s = {
            "timestamp": ts.isoformat(),
            "device_type": device,
            "protocol": protocol.lower(),
            "src_ip": src_ip, "dst_ip": dst_ip,
            "src_port": float(src_port), "dst_port": float(dst_port),
            "duration": round(duration, 6),
            "orig_bytes": float(o_bytes), "resp_bytes": float(r_bytes),
            "orig_pkts": float(o_pkts), "resp_pkts": float(r_pkts),
            "conn_state": conn_state, "history": history, "service": service,
            "local_orig": bool(src_priv), "local_resp": bool(dst_priv),
            "label": 0,  # Use int labels
            # Enhanced fields
            "is_adversarial": False,
            "evolution_stage": 0,
            "threat_actor_ttp_match": 0.0,
            "attack_chain_position": 0
        }
        s.update(self._b03_extras(protocol, src_priv, dst_priv))

        if service=="dns" or protocol.upper()=="DNS":
            s.update(self._dns_features(False))
        if service=="https" or protocol.upper() in {"HTTPS","SSL"}:
            s.update(self._ssl_features(False))
        if service=="mqtt" or protocol.upper()=="MQTT":
            s.update(self._mqtt_features(False))
            
        # Add SCADA features for industrial devices
        if protocol in ["Modbus", "DNP3"]:
            s.update(self.critical_infra_gen.generate_scada_traffic(protocol, is_attack=False))
        
        return s

    def generate_attack(self, attack_name: str):
        s = self.generate_benign()
        s["label"] = 1  # Use int labels
        atk = ATTACK_PATTERNS[attack_name]
        do_change = (self.rng.random() < np.clip(0.65 - 0.25*atk.stealth_level + self.rng.uniform(-0.03,0.03), 0.55, 0.75))

        if "flood" in attack_name and do_change:
            s["orig_pkts"]  = float(int(s["orig_pkts"]  * self.rng.uniform(1.55, 2.43)))
            s["orig_bytes"] = float(int(s["orig_bytes"] * self.rng.uniform(1.25, 1.78)))
        if "scanning" in attack_name and do_change:
            s["resp_pkts"]  = max(0.0, float(int(s["resp_pkts"]  * self.rng.uniform(0.42, 0.8))))
            s["resp_bytes"] = max(0.0, float(int(s["resp_bytes"] * self.rng.uniform(0.42, 0.8))))
            if self.rng.random() < 0.7:
                s["conn_state"] = self.rng.choice(["S0","REJ"])

        if s.get("service","")=="dns" or s.get("protocol","").upper()=="DNS":
            if do_change and "tunneling" in attack_name and self.rng.random()<0.5:
                base_q = s.get("dns_query","device.iot")
                add = "".join(self.rng.choice(list("0123456789abcdef"), size=self.rng.integers(16,40)))
                q = f"{add}.{base_q}"
                q = q[:max(35, min(80, len(q)))]
                s.update({"dns_query": q, "dns_qtype": self.rng.choice(["TXT","A"]),
                          "dns_rcode": 0.0, "dns_query_length": float(len(q)),
                          "dns_AA": False, "dns_TC": False, "dns_RD": True, "dns_RA": True})
        if s.get("service","")=="https":
            if do_change and "downgrade" in attack_name and self.rng.random()<0.4:
                s.update({"ssl_version": self.rng.choice(["TLSv11","TLSv12"]),
                          "ssl_cipher": self.rng.choice(["TLS_RSA_WITH_3DES_EDE_CBC_SHA",
                                                       "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256"]),
                          "ssl_established": bool(self.rng.integers(0,2)),
                          "ssl_validation_status": self.rng.choice(["ok","unable to get local issuer certificate"])})
        if s.get("service","")=="mqtt":
            if "flood" in attack_name and do_change:
                s["mqtt_message_rate"] = float(max(s.get("mqtt_message_rate",6.0), self.rng.uniform(18,70)))
                s["mqtt_payload_size"] = float(max(5.0, min(140.0, s.get("mqtt_payload_size",60.0)*self.rng.uniform(0.4,0.9))))
            if "auth_bypass" in attack_name and do_change:
                s["mqtt_qos"] = float(self.rng.choice([0.0,1.0]))
                s["mqtt_message_rate"] = float(max(s.get("mqtt_message_rate",5.0), self.rng.uniform(6,18)))

        s["bytes_per_second"] = (s["orig_bytes"] + s["resp_bytes"]) / (s["duration"] + 1e-3)
        s["pkts_per_second"]  = (s["orig_pkts"] + s["resp_pkts"]) / (s["duration"] + 1e-3)
        return s

    def generate_traditional_attack(self, attack_name: str) -> Dict:
        """Generate traditional network attack with realistic characteristics"""
        if attack_name not in TRADITIONAL_NETWORK_ATTACKS:
            raise ValueError(f"Unknown traditional attack pattern: {attack_name}")
        
        attack = TRADITIONAL_NETWORK_ATTACKS[attack_name]
        
        sample = self.generate_benign()
        sample["label"] = 1  # Use int labels
        sample["protocol"] = attack.target_protocols[0].lower()
        sample["attack_type"] = attack.name
        sample["attack_category"] = attack.category
        
        # Add traditional attack-specific features based on attack type
        if "icmp_flood" in attack_name:
            sample.update(self.traditional_net_gen.generate_icmp_flood(is_attack=True))
            sample["orig_pkts"] *= self.rng.uniform(10, 100)
            sample["orig_bytes"] *= self.rng.uniform(5, 20)
            sample["duration"] *= self.rng.uniform(0.1, 0.5)
            
        elif "tcp_syn_flood" in attack_name:
            sample.update(self.traditional_net_gen.generate_tcp_syn_flood(is_attack=True))
            sample["conn_state"] = "S0"
            sample["resp_pkts"] = max(0.0, sample["resp_pkts"] * 0.1)
            sample["resp_bytes"] = max(0.0, sample["resp_bytes"] * 0.1)
            
        elif "udp_flood" in attack_name:
            sample["protocol"] = "udp"
            sample["orig_pkts"] *= self.rng.uniform(20, 200)
            sample["orig_bytes"] *= self.rng.uniform(10, 50)
            sample["resp_pkts"] = max(0.0, sample["resp_pkts"] * 0.2)
            
        elif "wifi_deauth" in attack_name:
            sample.update(self.traditional_net_gen.generate_wifi_deauth(is_attack=True))
            sample["protocol"] = "wifi"
            sample["dst_port"] = 0.0
            sample["src_port"] = 0.0
            
        elif "arp_spoofing" in attack_name:
            sample.update(self.traditional_net_gen.generate_arp_spoofing(is_attack=True))
            sample["protocol"] = "arp"
            sample["dst_port"] = 0.0
            sample["src_port"] = 0.0
            
        elif "port_scan" in attack_name or "scanning" in attack_name:
            sample.update(self.traditional_net_gen.generate_port_scan(is_attack=True))
            sample["conn_state"] = self.rng.choice(["S0", "REJ", "SF"])
            sample["resp_pkts"] = max(1.0, sample["resp_pkts"] * 0.3)
            
        elif "http_flood" in attack_name:
            sample["protocol"] = "http"
            sample["dst_port"] = float(self.rng.choice([80, 8080]))
            sample["orig_pkts"] *= self.rng.uniform(50, 500)
            sample["orig_bytes"] *= self.rng.uniform(20, 100)
            
        elif "slowloris" in attack_name:
            sample["protocol"] = "http"
            sample["dst_port"] = float(self.rng.choice([80, 8080]))
            sample["duration"] *= self.rng.uniform(10, 100)
            sample["orig_bytes"] *= self.rng.uniform(0.1, 0.3)
            
        # Recalculate derived features
        sample["bytes_per_second"] = (sample["orig_bytes"] + sample["resp_bytes"]) / max(0.001, sample["duration"])
        sample["pkts_per_second"] = (sample["orig_pkts"] + sample["resp_pkts"]) / max(0.001, sample["duration"])
        
        return sample

    def generate_modern_attack(self, attack_name: str, time_context: int = 0) -> Dict:
        """Generate modern attack with evolution and adversarial properties"""
        if attack_name not in MODERN_ATTACK_PATTERNS:
            raise ValueError(f"Unknown modern attack pattern: {attack_name}")
        
        base_attack = MODERN_ATTACK_PATTERNS[attack_name]
        
        # Evolve attack based on time context
        if time_context > 0:
            evolved_attack = self.evolution_sim.evolve_attack_pattern(base_attack, time_context)
        else:
            evolved_attack = base_attack
        
        # Generate base sample
        sample = self.generate_benign()
        sample["label"] = 1  # Use int labels
        sample["protocol"] = self.rng.choice(evolved_attack.target_protocols).lower()
        
        # Add modern threat-specific features
        if evolved_attack.supply_chain_related:
            sample.update(self._supply_chain_features(evolved_attack))
        
        if evolved_attack.ai_ml_component:
            sample.update(self._ai_ml_features(evolved_attack))
        
        if evolved_attack.critical_infrastructure:
            scada_proto = self.rng.choice(["Modbus", "DNP3", "Ethernet/IP"])
            sample.update(self.critical_infra_gen.generate_scada_traffic(scada_proto, is_attack=True))
        
        # Apply adversarial techniques with some probability
        if self.rng.random() < 0.3:
            adversarial_variants = self.adversarial_gen.generate_adversarial_samples([sample], 1)
            sample = adversarial_variants[0]
        
        sample["evolution_stage"] = evolved_attack.evolution_stage
        sample["time_context_days"] = time_context
        sample["attack_type"] = evolved_attack.name
        sample["attack_category"] = evolved_attack.category
        
        return sample
    
    def _supply_chain_features(self, attack: ModernAttackPattern) -> Dict:
        """Generate supply chain attack-specific features"""
        return {
            "firmware_hash_mismatch": self.rng.choice([True, False]),
            "update_source_verification": self.rng.choice(["failed", "bypassed", "spoofed"]),
            "certificate_chain_anomaly": self.rng.choice([True, False]),
            "build_environment_compromise": self.rng.choice([True, False]),
            "dependency_confusion": self.rng.choice([True, False])
        }
    
    def _ai_ml_features(self, attack: ModernAttackPattern) -> Dict:
        """Generate AI/ML attack-specific features"""
        return {
            "model_accuracy_degradation": self.rng.uniform(0.05, 0.3),
            "gradient_anomaly_score": self.rng.uniform(0.1, 0.9),
            "federated_round_participation": self.rng.choice([True, False]),
            "inference_latency_increase": self.rng.uniform(1.1, 3.0),
            "model_output_confidence": self.rng.uniform(0.3, 0.7)
        }

# ================================================
# 7. ENHANCED DATASET GENERATOR (Refactored) - FIXED VERSION
# ================================================
class EnhancedIoTDatasetGenerator:
    def __init__(self, total_samples=50_000, modern_attack_ratio=0.3, adversarial_ratio=0.05, 
                 target_accuracy_range=(0.75, 0.85), verbose=True, seed=42):
        self.N = total_samples
        self.modern_attack_ratio = modern_attack_ratio
        self.adversarial_ratio = adversarial_ratio
        self.target_min, self.target_max = target_accuracy_range
        self.verbose = verbose
        self.rng = np.random.default_rng(seed)
        random.seed(seed)
        np.random.seed(seed)
        self.g = EnhancedRealisticTrafficGenerator(self.rng)

        # Track generation metadata for reproducibility
        self.generation_metadata = {
            "seed": seed,
            "timestamp": datetime.now().isoformat(),
            "total_samples": total_samples,
            "target_accuracy_range": target_accuracy_range
        }
        
        logger.info(f"Initialized generator with seed {seed}, target accuracy {target_accuracy_range}")

    def log(self, message):
        """Print message only if verbose is enabled"""
        if self.verbose:
            print(message)
            logger.info(message)

    def _ensure_realistic_coverage(self, df: pd.DataFrame) -> pd.DataFrame:
        """Ensure realistic protocol feature coverage to reduce missing values"""
        
        dns_cols = ["dns_query", "dns_qtype", "dns_rcode", "dns_query_length", "dns_AA", "dns_TC", "dns_RD", "dns_RA"]
        ai_ml_cols = ["model_accuracy_degradation", "gradient_anomaly_score", "federated_round_participation", 
                      "inference_latency_increase", "model_output_confidence"]
        scada_cols = ["scada_protocol", "scada_function_code", "scada_packet_size", "scada_response_time",
                      "scada_register_address", "scada_unit_id", "scada_transaction_id"]
        
        # Initialize missing columns with appropriate defaults
        for col in dns_cols:
            if col not in df.columns:
                if col in ["dns_AA", "dns_TC", "dns_RD", "dns_RA"]:
                    df[col] = False
                elif col in ["dns_rcode", "dns_query_length"]:
                    df[col] = 0.0
                else:
                    df[col] = ""
        
        for col in ai_ml_cols:
            if col not in df.columns:
                if col == "federated_round_participation":
                    df[col] = False
                else:
                    df[col] = np.nan
        
        for col in scada_cols:
            if col not in df.columns:
                if col in ["scada_function_code", "scada_packet_size", "scada_register_address", "scada_unit_id", "scada_transaction_id"]:
                    df[col] = 0
                elif col == "scada_response_time":
                    df[col] = 0.0
                else:
                    df[col] = ""
        
        # DNS features: Fill for 65% of samples
        dns_missing = df["dns_query"].isna() | (df["dns_query"] == "")
        dns_sample_size = int(len(df) * 0.65)
        if dns_missing.sum() > len(df) - dns_sample_size:
            missing_indices = df[dns_missing].index
            fill_indices = self.rng.choice(missing_indices, size=min(dns_sample_size, len(missing_indices)), replace=False)
            
            df.loc[fill_indices, "dns_query"] = self.rng.choice([
                "device.local", "update.vendor.com", "api.iot-platform.net", 
                "config.device.org", "ntp.pool.org", "firmware.device.io"
            ], size=len(fill_indices))
            df.loc[fill_indices, "dns_qtype"] = self.rng.choice(["A", "AAAA", "PTR"], size=len(fill_indices))
            df.loc[fill_indices, "dns_rcode"] = 0.0
            df.loc[fill_indices, "dns_query_length"] = df.loc[fill_indices, "dns_query"].str.len().astype(float)
            df.loc[fill_indices, "dns_AA"] = False
            df.loc[fill_indices, "dns_TC"] = False
            df.loc[fill_indices, "dns_RD"] = True
            df.loc[fill_indices, "dns_RA"] = True
        
        # AI/ML features: Fill for 40% of samples
        ai_missing = df["model_accuracy_degradation"].isna()
        ai_sample_size = int(len(df) * 0.40)
        if ai_missing.sum() > len(df) - ai_sample_size:
            missing_indices = df[ai_missing].index
            fill_indices = self.rng.choice(missing_indices, size=min(ai_sample_size, len(missing_indices)), replace=False)
            
            df.loc[fill_indices, "model_accuracy_degradation"] = self.rng.uniform(0.0, 0.1, size=len(fill_indices))
            df.loc[fill_indices, "gradient_anomaly_score"] = self.rng.uniform(0.0, 0.3, size=len(fill_indices))
            df.loc[fill_indices, "federated_round_participation"] = self.rng.choice([True, False], size=len(fill_indices))
            df.loc[fill_indices, "inference_latency_increase"] = self.rng.uniform(0.9, 1.3, size=len(fill_indices))
            df.loc[fill_indices, "model_output_confidence"] = self.rng.uniform(0.7, 0.95, size=len(fill_indices))
        
        # SCADA features: Fill for 50% of samples
        scada_missing = df["scada_protocol"].isna() | (df["scada_protocol"] == "")
        scada_sample_size = int(len(df) * 0.50)
        if scada_missing.sum() > len(df) - scada_sample_size:
            missing_indices = df[scada_missing].index
            fill_indices = self.rng.choice(missing_indices, size=min(scada_sample_size, len(missing_indices)), replace=False)
            
            protocols = self.rng.choice(["Modbus", "DNP3", "Ethernet/IP"], size=len(fill_indices))
            df.loc[fill_indices, "scada_protocol"] = protocols
            df.loc[fill_indices, "scada_function_code"] = self.rng.integers(1, 127, size=len(fill_indices))
            df.loc[fill_indices, "scada_packet_size"] = self.rng.integers(8, 300, size=len(fill_indices))
            df.loc[fill_indices, "scada_response_time"] = self.rng.uniform(0.01, 0.1, size=len(fill_indices))
            df.loc[fill_indices, "scada_register_address"] = self.rng.integers(0, 65535, size=len(fill_indices))
            df.loc[fill_indices, "scada_unit_id"] = self.rng.integers(1, 247, size=len(fill_indices))
            df.loc[fill_indices, "scada_transaction_id"] = self.rng.integers(1, 65535, size=len(fill_indices))
        
        self.log(f"DEBUG: _ensure_realistic_coverage returning DataFrame with shape {df.shape}")
        return df

    def _add_derived(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add derived features and ensure consistent types"""
        for c in ["orig_bytes","resp_bytes","orig_pkts","resp_pkts","duration"]:
            if c in df.columns: 
                df[c] = pd.to_numeric(df[c], errors="coerce").astype(float)
        
        df["bytes_ratio"] = df["orig_bytes"]/(df["resp_bytes"]+1.0)
        df["pkts_ratio"]  = df["orig_pkts"] /(df["resp_pkts"] +1.0)
        df["bytes_per_second"] = (df["orig_bytes"]+df["resp_bytes"])/(df["duration"]+1e-3)
        df["pkts_per_second"]  = (df["orig_pkts"] +df["resp_pkts"] )/(df["duration"]+1e-3)
        
        ts = pd.to_datetime(df["timestamp"])
        df["hour_of_day"] = ts.dt.hour
        df["day_of_week"] = ts.dt.dayofweek
        df["is_weekend"]  = (df["day_of_week"]>=5).astype(int)
        df["is_business_hours"] = ((df["hour_of_day"]>=9) & (df["hour_of_day"]<=17)).astype(int)
        df["is_failed_conn"] = df["conn_state"].isin(["REJ","S0","RSTOS0","RSTRH"]).astype(int)
        df["is_external_src"] = (~df["local_orig"]).astype(int)
        df["is_external_dst"] = (~df["local_resp"]).astype(int)
        
        return df

    def _noise(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add controlled noise to numeric features"""
        numeric = df.select_dtypes(include=[np.number]).columns
        protected = {"label","hour_of_day","day_of_week","is_weekend",
                     "is_business_hours","is_failed_conn","is_external_src","is_external_dst",
                     "is_adversarial","evolution_stage"}
        
        for col in numeric:
            if col in protected: continue
            if col in ["src_port","dst_port"]: continue
            
            if col in ["orig_bytes","resp_bytes"]: sigma = 0.15
            elif col in ["orig_pkts","resp_pkts"]: sigma = 0.20
            elif col=="duration": sigma = 0.25
            else: sigma = 0.10
            
            noise = self.rng.lognormal(0, sigma, len(df))
            df[col] = df[col]*noise
            
            if col in ["orig_bytes","resp_bytes","orig_pkts","resp_pkts","duration"]:
                df[col] = df[col].clip(lower=0.001)
        
        # Recalculate derived features
        df["bytes_per_second"] = (df["orig_bytes"]+df["resp_bytes"])/(df["duration"]+1e-3)
        df["pkts_per_second"]  = (df["orig_pkts"] +df["resp_pkts"] )/(df["duration"]+1e-3)
        return df

    def _zero_metadata_leakage(self, df: pd.DataFrame) -> pd.DataFrame:
        """CRITICAL FIX: Completely remove metadata leakage features"""
        leakage_cols = ["evolution_stage", "time_context_days", "attack_type", "attack_category", 
                       "is_adversarial", "adversarial_techniques"]
        
        # COMPLETELY REMOVE these columns rather than just zeroing them
        df = df.drop(columns=[col for col in leakage_cols if col in df.columns], errors='ignore')
        
        self.log(f"REMOVED metadata leakage features: {[c for c in leakage_cols if c in df.columns]}")
        return df

    def _attack_distribution(self, total_attacks):
        """Calculate attack distribution across all attack types"""
        weights = {}
        
        # Original attacks from ATTACK_PATTERNS
        for name, atk in ATTACK_PATTERNS.items():
            w = {"LOW":0.8,"MEDIUM":1.0,"HIGH":1.4}[atk.complexity]*(1.0+atk.stealth_level)
            weights[name] = w
            
        # Modern attacks from MODERN_ATTACK_PATTERNS
        for name, atk in MODERN_ATTACK_PATTERNS.items():
            w = {"LOW":0.8,"MEDIUM":1.0,"HIGH":1.4}[atk.complexity]*(1.0+atk.stealth_level)
            weights[name] = w * 1.2
            
        # Traditional network attacks from TRADITIONAL_NETWORK_ATTACKS  
        for name, atk in TRADITIONAL_NETWORK_ATTACKS.items():
            w = {"LOW":0.8,"MEDIUM":1.0,"HIGH":1.4}[atk.complexity]*(1.0+atk.stealth_level)
            weights[name] = w * 0.9
            
        Z = sum(weights.values())
        dist = {n:max(50,int(total_attacks*w/Z)) for n,w in weights.items()}
        
        # Distribute remainder
        cur = sum(dist.values())
        diff = total_attacks - cur
        keys = list(dist.keys())
        i = 0
        step = 1 if diff > 0 else -1
        
        for _ in range(abs(diff)):
            k = keys[i % len(keys)]
            if not (step < 0 and dist[k] <= 50):
                dist[k] += step
            i += 1
        return dist

    def _fill_neutral(self, df: pd.DataFrame) -> pd.DataFrame:
        """Fill missing values with neutral defaults"""
        num_like = ["orig_bytes","resp_bytes","orig_pkts","resp_pkts","src_port","dst_port",
                    "vlan_id","ip_ttl","dns_query_length","mqtt_topic_length","mqtt_payload_size",
                    "mqtt_qos","mqtt_message_rate","dns_rcode","bytes_per_second","pkts_per_second",
                    "hour_of_day","day_of_week","pkts_ratio","bytes_ratio","duration","label",
                    "threat_actor_ttp_match","attack_chain_position"]
        
        for c in num_like:
            if c in df.columns: 
                df[c] = pd.to_numeric(df[c], errors="coerce")
        
        # Fill numeric columns only
        for c in [c for c in num_like if c in df.columns]:
            df[c] = df[c].fillna(0.0)
        
        return df

    def add_threat_intelligence_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add threat intelligence and contextual features"""
        df["threat_actor_ttp_match"] = self.rng.uniform(0, 1, len(df))
        df["geolocation_risk_score"] = self.rng.uniform(0, 1, len(df))
        df["reputation_score"] = self.rng.uniform(0, 1, len(df))
        
        # Attack chain context
        df["attack_chain_position"] = self.rng.integers(1, 6, len(df))
        df["lateral_movement_indicator"] = self.rng.choice([True, False], len(df))
        
        # Zero-day indicators
        df["signature_evasion_score"] = self.rng.uniform(0, 1, len(df))
        df["behavioral_anomaly_score"] = self.rng.uniform(0, 1, len(df))
        
        return df

    def _adversarial_generation(self, df: pd.DataFrame) -> pd.DataFrame:
        """Generate controlled adversarial samples"""
        if self.adversarial_ratio <= 0:
            self.log("Skipping adversarial generation (ratio = 0)")
            return df
            
        self.log(f"Generating adversarial samples with ratio {self.adversarial_ratio:.1%}")
        
        # Ensure we have both classes
        benign_samples = df[df["label"] == 0]
        attack_samples = df[df["label"] == 1]
        
        if len(benign_samples) == 0 or len(attack_samples) == 0:
            self.log("Warning: Missing class data for adversarial generation")
            return df
        
        # Use controlled samples to avoid memory issues
        max_samples = min(1000, int(len(df) * 0.2))
        benign_dict = benign_samples.sample(n=min(max_samples, len(benign_samples)), random_state=42).to_dict('records')
        attack_dict = attack_samples.sample(n=min(max_samples, len(attack_samples)), random_state=42).to_dict('records')
        
        adversarial_samples = []
        target_count = min(int(len(df) * self.adversarial_ratio), 2500)  # Cap at 2500
        
        for i in range(target_count):
            try:
                # Alternate between making benign look like attacks and vice versa
                if i % 2 == 0 and benign_dict:
                    base_sample = self.rng.choice(benign_dict).copy()
                    # Apply boundary manipulation to make benign look suspicious
                    adv_sample = self.g.adversarial_gen._boundary_manipulation(base_sample, 1)
                elif attack_dict:
                    base_sample = self.rng.choice(attack_dict).copy()
                    # Apply boundary manipulation to make attack look benign
                    adv_sample = self.g.adversarial_gen._boundary_manipulation(base_sample, 0)
                else:
                    continue
                    
                # Mark as adversarial (will be removed later)
                adv_sample["is_adversarial"] = True
                adv_sample["adversarial_techniques"] = ["boundary_manipulation"]
                
                adversarial_samples.append(adv_sample)
                
            except Exception as e:
                self.log(f"Warning: Failed to create adversarial sample {i}: {e}")
                continue
        
        # Add adversarial samples to dataset
        if adversarial_samples:
            adv_df = pd.DataFrame(adversarial_samples)
            df = pd.concat([df, adv_df], ignore_index=True)
            self.log(f"Added {len(adversarial_samples):,} adversarial samples")
        
        return df

    # ================================================
    # PUBLICATION-READY FUSION PIPELINE
    # ================================================

    def _align_distributions_via_ecdf(self, df, feature, src_idx, dst_idx, frac=0.8):
        """Align feature distributions using ECDF mapping"""
        src = df.loc[src_idx, feature].dropna().to_numpy()
        dst = df.loc[dst_idx, feature].dropna().to_numpy()
        
        if len(src) == 0 or len(dst) == 0: 
            return df
            
        k = int(len(src) * frac)
        if k == 0:
            return df
            
        take = self.rng.choice(src_idx, size=k, replace=False)
        x = df.loc[take, feature].to_numpy()
        
        # Quantiles in src distribution
        sx = np.sort(src)
        dq = np.searchsorted(sx, x, side="right") / len(sx)
        
        # Map to dst distribution quantiles
        dy = np.sort(dst)
        mapped = dy[(dq * (len(dy) - 1)).astype(int)]
        df.loc[take, feature] = mapped
        
        return df

    def _targeted_label_flips(self, df, top_feats, flip_cap=0.08):
        """Flip labels for most ambiguous samples using surrogate model"""
        try:
            from sklearn.linear_model import LogisticRegression
            from sklearn.preprocessing import StandardScaler
            
            # Prepare features for surrogate
            X_feats = df[top_feats].copy()
            
            # Handle missing values
            for col in X_feats.columns:
                if X_feats[col].isna().any():
                    X_feats[col] = X_feats[col].fillna(X_feats[col].median())
            
            # Standardize features
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X_feats)
            y = df["label"].values
            
            # Train simple surrogate
            surrogate = LogisticRegression(random_state=42, max_iter=1000)
            surrogate.fit(X_scaled, y)
            
            # Get prediction probabilities
            proba = surrogate.predict_proba(X_scaled)[:, 1]
            
            # Find most ambiguous samples (closest to 0.5)
            ambiguity = np.abs(proba - 0.5)
            n_flips = min(int(len(df) * flip_cap), len(df))
            flip_indices = np.argsort(ambiguity)[:n_flips]
            
            # Flip labels
            df.loc[df.index[flip_indices], "label"] = 1 - df.loc[df.index[flip_indices], "label"]
            
            self.log(f"Flipped {n_flips} most ambiguous labels")
            return df, flip_indices
            
        except Exception as e:
            self.log(f"Warning: Label flipping failed: {e}")
            return df, []

    def _clip_and_stabilize(self, df):
        """Clip numeric features to realistic bounds and recompute derived features"""
        
        # Clip key features to realistic bounds
        bounds = {
            "orig_bytes": 1e7,
            "resp_bytes": 1e7, 
            "orig_pkts": 1e6,
            "resp_pkts": 1e6,
            "pkts_per_second": 5e5,
            "bytes_per_second": 1e8,
            "duration": 3600.0  # 1 hour max
        }
        
        for feat, max_val in bounds.items():
            if feat in df.columns:
                df[feat] = df[feat].clip(upper=max_val)
                
        # Recompute derived features
        df["bytes_ratio"] = df["orig_bytes"] / (df["resp_bytes"] + 1.0)
        df["pkts_ratio"] = df["orig_pkts"] / (df["resp_pkts"] + 1.0) 
        df["bytes_per_second"] = (df["orig_bytes"] + df["resp_bytes"]) / df["duration"].clip(lower=0.001)
        df["pkts_per_second"] = (df["orig_pkts"] + df["resp_pkts"]) / df["duration"].clip(lower=0.001)
        
        return df

    def _iterative_fusion_pipeline(self, df):
        """Apply iterative fusion to achieve 75-85% baseline accuracy"""
        
        self.log("Starting iterative fusion pipeline...")
        
        # Safety suspects to always include
        safety_suspects = [
            "duration", "bytes_per_second", "pkts_per_second", "bytes_ratio", "pkts_ratio",
            "orig_bytes", "resp_bytes", "orig_pkts", "resp_pkts", "dst_port", 
            "dns_query_length", "mqtt_message_rate", "mqtt_payload_size", "mqtt_topic_length"
        ]
        
        mapped_frac = 0.85  # Start more aggressively
        max_iterations = 8  # Allow more iterations
        
        for iteration in range(1, max_iterations + 1):
            self.log(f"Iteration {iteration}: Testing separability...")
            
            # Measure current separability
            aucs = single_feature_auc(df, topn=20)
            top_feats = [f for f, _ in aucs[:12]]  # Top 12 separating features
            
            # Always include safety suspects
            top_feats.extend([f for f in safety_suspects if f in df.columns and f not in top_feats])
            top_feats = list(set(top_feats))[:15]  # Limit to 15 features
            
            self.log(f"Top separating features: {top_feats[:8]}...")
            
            # Get class indices
            benign_idx = df.index[df["label"] == 0].to_numpy()
            attack_idx = df.index[df["label"] == 1].to_numpy()
            
            # Apply ECDF mapping for each top feature
            for feat in top_feats:
                if feat in df.columns:
                    # Map both directions
                    df = self._align_distributions_via_ecdf(df, feat, attack_idx, benign_idx, mapped_frac)
                    df = self._align_distributions_via_ecdf(df, feat, benign_idx, attack_idx, mapped_frac)
            
            # Apply targeted label flips (early iterations only)
            if iteration <= 3:
                df, flip_indices = self._targeted_label_flips(df, [f for f in top_feats if f in df.columns], flip_cap=0.06)
            
            # Clip and stabilize
            df = self._clip_and_stabilize(df)
            
            # Test current accuracy
            try:
                validator_results = run_baseline(df, validator_style=True)
                strict_results = run_baseline(df, validator_style=False)
                
                v_acc = validator_results['test']
                s_acc = strict_results['test']
                
                self.log(f"Iteration {iteration}: Validator={v_acc:.3f}, Strict={s_acc:.3f}")
                
                # Check if we've hit the target
                if self.target_min <= v_acc <= self.target_max and self.target_min <= s_acc <= self.target_max:
                    self.log(f"Target achieved in iteration {iteration}!")
                    return df, iteration
                
                # Adjust parameters based on results
                if v_acc > self.target_max or s_acc > self.target_max:
                    mapped_frac = min(0.95, mapped_frac + 0.05)
                    self.log(f"Increasing mapping fraction to {mapped_frac:.2f}")
                elif v_acc < self.target_min or s_acc < self.target_min:
                    mapped_frac = max(0.60, mapped_frac - 0.05) 
                    self.log(f"Decreasing mapping fraction to {mapped_frac:.2f}")
                    
            except Exception as e:
                self.log(f"Baseline evaluation failed in iteration {iteration}: {e}")
                
        self.log("Iterative fusion completed")
        return df, max_iterations

    def generate(self) -> pd.DataFrame:
        """Generate complete IoT dataset with iterative fusion pipeline"""
        
        # CRITICAL FIX: Use 50/50 class balance
        n_benign = self.N // 2
        n_attack = self.N - n_benign
        
        self.log(f"Generating BALANCED dataset: {n_benign:,} benign + {n_attack:,} attack samples")
        self.log(f"Modern attack ratio: {self.modern_attack_ratio:.1%}")
        self.log(f"Adversarial ratio: {self.adversarial_ratio:.1%}")

        # Build benign samples
        rows = []
        for i in range(n_benign):
            if i > 0 and i % 5000 == 0:
                self.log(f"  Benign: {i:,}/{n_benign:,}")
            rows.append(self.g.generate_benign())
            
        # Build attack samples
        dist = self._attack_distribution(n_attack)
        for name, cnt in dist.items():
            self.log(f"  Attack: {name} x {cnt}")
            for _ in range(cnt):
                if name in MODERN_ATTACK_PATTERNS:
                    time_context = self.rng.integers(0, 730)
                    rows.append(self.g.generate_modern_attack(name, time_context))
                elif name in TRADITIONAL_NETWORK_ATTACKS:
                    rows.append(self.g.generate_traditional_attack(name))
                else:
                    rows.append(self.g.generate_attack(name))

        # Construct DataFrame
        df = pd.DataFrame(rows)
        
        # Ensure int labels
        df["label"] = df["label"].astype(int)
        
        # Apply pipeline stages
        self.log("Ensuring realistic protocol feature coverage...")
        df = self._ensure_realistic_coverage(df)
        
        self.log("Generating adversarial samples...")
        df = self._adversarial_generation(df)
        
        self.log("Adding derived features and noise...")
        df = self._add_derived(df)
        df = self._noise(df)
        
        self.log("Filling neutral values...")
        df = self._fill_neutral(df)
        df = self.add_threat_intelligence_features(df)
        
        # Apply iterative fusion to hit target accuracy
        df, iterations = self._iterative_fusion_pipeline(df)
        
        # CRITICAL: Zero metadata leakage AFTER fusion but BEFORE final export
        df = self._zero_metadata_leakage(df)
        
        # Final defensive check
        if df is None or not hasattr(df, "columns"):
            raise RuntimeError("Dataset generation failed — df is None or invalid at end of generate()")
            
        self.log(f"Generation completed in {iterations} fusion iterations")
        return df

# ================================================
# 8. POST-PROCESSING HELPERS (Complete from original)
# ================================================

BOOL_LIKE = [
    "dns_AA","dns_TC","dns_RD","dns_RA","ssl_established","local_orig","local_resp",
    "is_adversarial","firmware_hash_mismatch","certificate_chain_anomaly",
    "build_environment_compromise","dependency_confusion","federated_round_participation",
    "lateral_movement_indicator"
]

OBJ_EMPTY = [
    "wlan_ssid","wlan_bssid","tcp_flags","ssl_version","ssl_cipher",
    "ssl_validation_status","ssl_server_name","dns_query","dns_qtype","direction","mac_src_oui",
    "update_source_verification","adversarial_techniques","scada_protocol"
]

def coerce_and_fill_types(df: pd.DataFrame) -> pd.DataFrame:
    # ensure object columns exist and are strings
    for c in OBJ_EMPTY:
        if c not in df.columns:
            df[c] = ""
        if df[c].dtype != object:
            df[c] = df[c].astype(object)
        if df[c].isna().any():
            df.loc[df[c].isna(), c] = ""
    # ensure bool-like columns exist and are bool
    for c in BOOL_LIKE:
        if c not in df.columns:
            df[c] = False
        df[c] = pd.Series(df[c], dtype="boolean").fillna(False).astype(bool)
    return df

def inject_wifi_flows(df: pd.DataFrame, frac=0.05, seed=7) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n = int(len(df)*frac)
    if n <= 0:
        return df
    idx = rng.choice(df.index.values, size=n, replace=False)
    ouis = np.array(["00:1A:79","3C:5A:B4","00:16:6C","F0:27:2D","BC:92:6B","24:6F:28"])
    df.loc[idx,"wlan_ssid"]  = rng.choice(["HomeNet","IoT_VLAN","CityMesh","FactoryAP"], size=n)
    df.loc[idx,"wlan_bssid"] = [
        f"{rng.choice(ouis)}:{rng.integers(0,256):02x}:{rng.integers(0,256):02x}" for _ in range(n)
    ]
    return df

def smear_protocol_features(df: pd.DataFrame, frac=0.90, attack_frac=0.08, seed=42) -> pd.DataFrame:
    """Cross-contaminate protocol-specific columns to weaken protocol↔label leakage"""
    rng = np.random.default_rng(seed)
    n = int(len(df) * frac)
    if n <= 0:
        return df
    b_idx = df.index[df["label"]==0].to_numpy()
    a_idx = df.index[df["label"]==1].to_numpy()
    nb = min(int(n*(1.0-attack_frac)), len(b_idx))
    na = min(n-nb, len(a_idx))
    rows = np.concatenate([
        rng.choice(b_idx, size=nb, replace=False) if nb>0 else np.array([], dtype=int),
        rng.choice(a_idx, size=na, replace=False) if na>0 else np.array([], dtype=int)
    ])
    if rows.size == 0:
        return df

    # MQTT
    mq = {"mqtt_topic_length","mqtt_payload_size","mqtt_qos","mqtt_message_rate"}
    if mq.issubset(df.columns):
        df.loc[rows,"mqtt_topic_length"] = rng.integers(12,52, size=rows.size).astype(float)
        df.loc[rows,"mqtt_payload_size"] = rng.integers(30,360,size=rows.size).astype(float)
        df.loc[rows,"mqtt_qos"] = rng.choice([0.0,1.0,2.0], size=rows.size, p=[0.55,0.35,0.10]).astype(float)
        df.loc[rows,"mqtt_message_rate"] = rng.integers(2,22,size=rows.size).astype(float)

    # DNS
    dset = {"dns_query","dns_qtype","dns_rcode","dns_query_length","dns_AA","dns_TC","dns_RD","dns_RA"}
    if dset.issubset(df.columns):
        doms = np.array(["firmware.vendor.com","update.smartdevice.io",
                         "api.iot-platform.net","mqtt.cloud-provider.com",
                         "device.home-automation.org"], dtype=object)
        q = rng.choice(doms, size=rows.size)
        df.loc[rows,"dns_query"] = q
        df.loc[rows,"dns_qtype"] = rng.choice(["A","AAAA","TXT"], size=rows.size, p=[0.7,0.25,0.05])
        df.loc[rows,"dns_rcode"] = 0.0
        df.loc[rows,"dns_query_length"] = pd.Series(q, dtype=object).str.len().astype(float).values
        df.loc[rows,"dns_AA"] = False; df.loc[rows,"dns_TC"] = False
        df.loc[rows,"dns_RD"] = True;  df.loc[rows,"dns_RA"] = True

    # SSL/TLS
    ssl = {"ssl_version","ssl_cipher","ssl_established","ssl_validation_status","ssl_server_name"}
    if ssl.issubset(df.columns):
        df.loc[rows,"ssl_version"] = rng.choice(["TLSv12","TLSv13"], size=rows.size, p=[0.6,0.4])
        df.loc[rows,"ssl_cipher"]  = rng.choice(["TLS_AES_256_GCM_SHA384",
                                                 "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256"], size=rows.size)
        df.loc[rows,"ssl_established"] = True
        df.loc[rows,"ssl_validation_status"] = "ok"
        df.loc[rows,"ssl_server_name"] = [f"device{v}.iot.com" for v in rng.integers(1000,9999,size=rows.size)]
    return df

def apply_final_postprocess(df: pd.DataFrame) -> pd.DataFrame:
    df = coerce_and_fill_types(df)
    df = inject_wifi_flows(df, frac=0.05, seed=7)
    df = smear_protocol_features(df, frac=0.90, attack_frac=0.08, seed=42)
    # Guard: drop any straggler leak columns if present
    for c in ["attack_name","attack_category","severity","is_attack","ground_truth",
              "y","y_true","class","type","label_str","label_text","leak"]:
        if c in df.columns:
            df.drop(columns=[c], inplace=True, errors="ignore")
    return df

# ================================================
# 9. BASELINES & EXPORTS (Enhanced for Publication)
# ================================================

def prepare_for_baseline(df: pd.DataFrame, validator_style=True):
    """Prepare X, y with comprehensive leak-resistant preprocessing"""
    metadata_leakage_cols = {
        "evolution_stage","time_context_days","attack_type","attack_category",
        "is_adversarial","adversarial_techniques"
    }
    drop_common = {
        "timestamp","src_ip","dst_ip","device_type","dns_query",
        "ssl_server_name","wlan_ssid","wlan_bssid","mac_src_oui",
        "tcp_flags","direction","update_source_verification"
    }
    all_drop = drop_common.union(metadata_leakage_cols)
    drop_strict_extra = {"protocol","service","ssl_version","ssl_cipher","ssl_validation_status","dns_qtype"}

    X = df.drop(columns=[c for c in all_drop if c in df.columns], errors='ignore').copy()
    if "label" not in X.columns:
        raise ValueError("label column missing")
    y = X.pop("label").astype(int).values

    obj_cols = [c for c in X.columns if X[c].dtype==object]
    keep_objs = {"protocol","service"} if validator_style else set()
    keep_objs = keep_objs.intersection(set(X.columns))
    onehot_cols = [c for c in obj_cols if c in keep_objs]
    drop_objs = [c for c in obj_cols if c not in keep_objs]

    if drop_objs:
        X.drop(columns=drop_objs, inplace=True, errors="ignore")
    if not validator_style:
        X.drop(columns=[c for c in drop_strict_extra if c in X.columns], inplace=True, errors="ignore")
    if onehot_cols:
        X = pd.get_dummies(X, columns=onehot_cols, dummy_na=False)

    # bool→int; stray objects→numeric
    for c in X.select_dtypes(include=["bool"]).columns:
        X[c] = X[c].astype(int)
    for c in X.columns:
        if X[c].dtype==object:
            X[c] = pd.to_numeric(X[c], errors="coerce").fillna(0.0)

    return X, y

def run_baseline(df: pd.DataFrame, validator_style=True):
    """Enhanced baseline evaluation for publication"""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split, cross_val_score
    from sklearn.metrics import classification_report

    X, y = prepare_for_baseline(df, validator_style=validator_style)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    rf = RandomForestClassifier(n_estimators=350, max_depth=None, n_jobs=-1, random_state=42)
    rf.fit(Xtr, ytr)
    train_acc = rf.score(Xtr, ytr)
    test_acc  = rf.score(Xte, yte)
    cv = cross_val_score(rf, Xtr, ytr, cv=5, n_jobs=-1)
    
    print(f"RF baseline ({'VALIDATOR' if validator_style else 'STRICT'})  train={train_acc:.3f}  test={test_acc:.3f}  CV={cv.mean():.3f} ± {cv.std():.3f}")

    print("\nClassification report (hold-out):")
    print(classification_report(yte, rf.predict(Xte)))
    return {"train":train_acc,"test":test_acc,"cv_mean":cv.mean(),"cv_std":cv.std()}

def comprehensive_baseline_evaluation(df: pd.DataFrame):
    """Multi-algorithm evaluation for publication"""
    try:
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.linear_model import LogisticRegression
        from sklearn.svm import SVC
        from sklearn.model_selection import cross_val_score
        from sklearn.preprocessing import StandardScaler
        
        X, y = prepare_for_baseline(df, validator_style=True)
        
        results = {}
        
        # RandomForest
        rf = RandomForestClassifier(n_estimators=100, random_state=42)
        rf_cv = cross_val_score(rf, X, y, cv=5, scoring='accuracy')
        results['RandomForest'] = {'mean': rf_cv.mean(), 'std': rf_cv.std()}
        
        # Logistic Regression
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        lr = LogisticRegression(random_state=42, max_iter=1000)
        lr_cv = cross_val_score(lr, X_scaled, y, cv=5, scoring='accuracy')
        results['LogisticRegression'] = {'mean': lr_cv.mean(), 'std': lr_cv.std()}
        
        # SVM (on subset due to computational cost)
        if len(X) <= 10000:  # Only for smaller datasets
            svm = SVC(random_state=42)
            svm_cv = cross_val_score(svm, X_scaled[:5000], y[:5000], cv=3, scoring='accuracy')
            results['SVM'] = {'mean': svm_cv.mean(), 'std': svm_cv.std()}
        
        print("\n=== COMPREHENSIVE BASELINE EVALUATION ===")
        for algorithm, metrics in results.items():
            print(f"{algorithm}: {metrics['mean']:.3f} ± {metrics['std']:.3f}")
        
        return results
        
    except Exception as e:
        print(f"Comprehensive evaluation failed: {e}")
        return {}

def single_feature_auc(df: pd.DataFrame, topn=12):
    """Return list of (feature, |AUC-0.5|) sorted descending"""
    from sklearn.metrics import roc_auc_score
    y = df["label"].astype(int).values
    aucs = []
    for col in df.select_dtypes(include=[np.number]).columns:
        if col == "label": 
            continue
        x = df[col].values
        if np.all(x == x[0]):
            continue
        try:
            auc = roc_auc_score(y, x)
            aucs.append((col, abs(auc-0.5)))
        except Exception:
            pass
    aucs.sort(key=lambda t: t[1], reverse=True)
    print("\nSingle-feature AUC distance from 0.5 (top):")
    for c,d in aucs[:topn]:
        print(f"  {c:28s} AUC≈{d+0.5:.3f}")
    return aucs

def export_publication_dataset(df, base="AXIOM-IoT"):
    """Export with full documentation for publication"""
    out = Path("publication_datasets")
    out.mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Full dataset
    full_path = out / f"{base}_{ts}.csv"
    df.to_csv(full_path, index=False)

    # Model-ready version (conservative drops for reproducibility)
    drop_cols = {
        "timestamp","src_ip","dst_ip","device_type","protocol","service",
        "ssl_version","ssl_cipher","ssl_server_name","ssl_validation_status",
        "dns_query","dns_qtype","direction","tcp_flags","wlan_ssid","wlan_bssid","mac_src_oui",
        "adversarial_techniques","update_source_verification"
        # NOTE: metadata leakage already removed by _zero_metadata_leakage()
    }
    model_df = df.drop(columns=[c for c in drop_cols if c in df.columns], errors="ignore")
    model_path = out / f"{base}_modelready_{ts}.csv"
    model_df.to_csv(model_path, index=False)
    
    # Generate metadata file
    metadata = {
        "generation_timestamp": ts,
        "dataset_version": "Publication-Ready AXIOM-IoT",
        "total_samples": len(df),
        "feature_count": df.shape[1],
        "class_distribution": df["label"].value_counts().to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "feature_types": df.dtypes.astype(str).to_dict(),
        "reproducibility_seed": 42,
        "methodology": "Iterative ECDF-based fusion with targeted label flips for controlled difficulty"
    }
    
    metadata_path = out / f"{base}_metadata_{ts}.json"
    with open(metadata_path, 'w') as f:
        json.dump(metadata, f, indent=2, default=str)
    
    print(f"\n📊 PUBLICATION DATASET EXPORTED")
    print(f"  Full dataset: {full_path}")
    print(f"  Model-ready: {model_path}")
    print(f"  Metadata: {metadata_path}")
    print(f"  📈 Shape: {df.shape[0]:,} rows × {df.shape[1]} features")
    print(f"  📋 Class balance: {df['label'].value_counts().to_dict()}")
    
    return str(full_path), str(model_path), str(metadata_path)

# ================================================
# 10. OPTIONAL PCAP WRITER (Complete from original)
# ================================================
def write_micro_pcaps(df: pd.DataFrame, out_dir="publication_pcaps", per_family=12, seed=1337):
    if not SCAPY_OK:
        print("PCAP writing skipped (Scapy not available).")
        return []
    rng = np.random.default_rng(seed)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    
    families = ["DDoS","Impersonation","Authentication_Bypass","Data_Exfiltration",
                "Reconnaissance","Protocol_Downgrade","Supply_Chain","Botnet",
                "AI_ML_Attack","Critical_Infrastructure","Traditional_DDoS","WiFi_Layer"]
    written = []
    
    for fam in families:
        fam_dir = out / fam
        fam_dir.mkdir(parents=True, exist_ok=True)
        pkts = []
        
        for _ in range(per_family):
            s_ip = f"10.0.0.{rng.integers(2,255)}"
            d_ip = f"192.168.1.{rng.integers(2,255)}"
            sport = rng.integers(1024,65536)
            dport = int(rng.choice([80,1883,443,5683,53,502]))
            
            l4_tcp = rng.random() < 0.6
            if l4_tcp:
                L4 = TCP(sport=int(sport), dport=int(dport), flags="PA")
            else:
                L4 = UDP(sport=int(sport), dport=int(dport))
                
            ttl = max(1, min(255, int(rng.normal(64, 10))))
            pkt = Ether()/IP(src=s_ip, dst=d_ip, ttl=ttl)/L4/Raw(os.urandom(int(rng.integers(20,121))))
            pkts.append(pkt)
            
        pcap_path = fam_dir / f"{re.sub(r'[^A-Za-z0-9_]+','_', fam)}.pcap"
        wrpcap(str(pcap_path), pkts)
        written.append(str(pcap_path))
        print(f"Wrote {len(pkts)} packets → {pcap_path}")
        
    return written

# ================================================
# 11. MAIN EXECUTION FUNCTION (Publication-Ready)
# ================================================
def main(total=50_000, modern_attack_ratio=0.4, adversarial_ratio=0.05, 
         target_accuracy_range=(0.75, 0.85), write_pcaps=False, verbose=True, seed=42):
    
    print("=" * 80)
    print("COMPLETE PUBLICATION-READY Enhanced AXIOM-IoT Generator")
    print("Modern Threats + Adversarial Robustness + Attack Evolution + Critical Infrastructure")
    print("=" * 80)
    
    gen = EnhancedIoTDatasetGenerator(
        total_samples=total,
        modern_attack_ratio=modern_attack_ratio,
        adversarial_ratio=adversarial_ratio,
        target_accuracy_range=target_accuracy_range,
        verbose=verbose,
        seed=seed
    )
    
    # Generate the dataset
    df = gen.generate()

    # Final post-process: typed fills + WiFi + protocol smear
    df = apply_final_postprocess(df)

    # Shuffle for final randomization
    df = df.sample(frac=1, random_state=seed).reset_index(drop=True)

    print(f"\n✅ PUBLICATION-READY DATASET GENERATED")
    print(f"📊 Shape: {len(df):,} rows × {df.shape[1]} columns")
    print(f"📋 Class distribution: {df['label'].value_counts().to_dict()}")
    print(f"🎯 Target accuracy range: {target_accuracy_range}")

    # Comprehensive baseline evaluation
    print(f"\n🔬 COMPREHENSIVE BASELINE EVALUATION")
    validator_results = run_baseline(df, validator_style=True)
    strict_results = run_baseline(df, validator_style=False)
    
    # Multi-algorithm comparison
    comprehensive_results = comprehensive_baseline_evaluation(df)

    # Feature separability analysis
    print(f"\n📈 FEATURE SEPARABILITY ANALYSIS")
    aucs = single_feature_auc(df, topn=15)

    # Export with full documentation
    full_csv, model_csv, metadata_json = export_publication_dataset(df)

    # Optional PCAPs
    if write_pcaps:
        print(f"\n📦 Generating micro-PCAPs...")
        pcap_files = write_micro_pcaps(df)
        print(f"Generated {len(pcap_files)} PCAP files")

    # Final publication readiness check
    v_acc = validator_results['test']
    s_acc = strict_results['test']
    target_min, target_max = target_accuracy_range
    
    print(f"\n🎯 PUBLICATION READINESS ASSESSMENT")
    print(f"📊 Validator accuracy: {v_acc:.3f} (target: {target_min:.2f}-{target_max:.2f})")
    print(f"📊 Strict accuracy: {s_acc:.3f} (target: {target_min:.2f}-{target_max:.2f})")
    
    if target_min <= v_acc <= target_max and target_min <= s_acc <= target_max:
        print("✅ PUBLICATION READY: Target accuracy achieved with comprehensive feature set!")
    elif v_acc > target_max or s_acc > target_max:
        print("⚠️  ACCURACY TOO HIGH: May need additional fusion iterations")
    else:
        print("⚠️  ACCURACY TOO LOW: May need reduced fusion aggressiveness")
    
    print(f"\n📑 DATASET CHARACTERISTICS")
    print(f"  • Balanced 50/50 class distribution")
    print(f"  • {len([c for c in df.columns if 'dns_' in c])} DNS security features")
    print(f"  • {len([c for c in df.columns if 'mqtt_' in c])} MQTT/IoT protocol features") 
    print(f"  • {len([c for c in df.columns if 'ssl_' in c])} SSL/TLS security features")
    print(f"  • {len([c for c in df.columns if 'scada_' in c])} SCADA/Industrial features")
    print(f"  • {len([c for c in df.columns if any(x in c for x in ['icmp_', 'tcp_', 'wifi_', 'arp_'])])} Traditional network attack features")
    print(f"  • Complete metadata leakage prevention")
    print(f"  • Reproducible with seed {seed}")

    return df, full_csv, model_csv

# Execute the complete publication-ready generator
if __name__ == "__main__":
    dataset, full_path, model_path = main(
        total=50_000,
        modern_attack_ratio=0.4,
        adversarial_ratio=0.05,
        target_accuracy_range=(0.75, 0.85),
        write_pcaps=False,
        verbose=True,
        seed=42
    )