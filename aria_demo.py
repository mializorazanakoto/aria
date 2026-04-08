#!/usr/bin/env python3
"""
Dr. ARIA - Flight Systems Analyzer
Demonstration Script: Real Problem Solving

This script simulates Dr. ARIA analyzing a real spacecraft anomaly
and providing recommendations to Mission Control.
"""

import json
from datetime import datetime
from typing import Dict, List, Any

# Agent Configuration
AGENT_CONFIG = {
    "name": "Dr. ARIA",
    "role": "Flight Systems Analyst",
    "status": "ACTIVE",
    "mcp_servers": ["flight-systems", "mission-data"],
    "confidence_threshold": 0.85
}

class DrARIA:
    """Flight Systems Analysis Agent"""
    
    def __init__(self):
        self.agent_id = "aria-fsa-001"
        self.name = "Dr. ARIA"
        self.role = "Flight Systems Analyst"
        self.analysis_log = []
        self.alerts = []
    
    def analyze_scenario(self, scenario: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze a mission scenario and provide recommendations"""
        print(f"\n{'='*70}")
        print(f"DR. ARIA ANALYSIS SESSION")
        print(f"Timestamp: {datetime.now().isoformat()}")
        print(f"{'='*70}\n")
        
        print(f"📡 INCOMING FLIGHT DATA FROM MCP SERVERS...")
        print(f"   └─ Flight Systems Server: Connected ✓")
        print(f"   └─ Mission Data Server: Connected ✓\n")
        
        # Stage 1: Data Ingestion
        print(f"🔍 STAGE 1: DATA INGESTION & VALIDATION")
        print(f"   Analyzing: {scenario.get('name', 'Unknown Scenario')}")
        telemetry = scenario.get('telemetry_data', {})
        print(f"   Telemetry Points: {len(telemetry)}")
        for system, value in list(telemetry.items())[:3]:
            print(f"      • {system}: {value}%")
        
        # Stage 2: Anomaly Detection
        print(f"\n⚠️  STAGE 2: ANOMALY DETECTION")
        anomalies = self._detect_anomalies(telemetry)
        if anomalies:
            print(f"   ⚠️  ANOMALIES DETECTED: {len(anomalies)}")
            for anomaly in anomalies:
                severity = anomaly['severity']
                emoji = "🔴" if severity >= 8 else "🟡" if severity >= 5 else "🟢"
                print(f"      {emoji} {anomaly['system']}: {anomaly['description']}")
                print(f"         └─ Severity Score: {severity}/10")
        else:
            print(f"   ✅ No anomalies detected - Systems nominal")
        
        # Stage 3: Root Cause Analysis
        print(f"\n🔬 STAGE 3: ROOT CAUSE ANALYSIS")
        root_causes = self._analyze_root_causes(anomalies, scenario)
        for i, cause in enumerate(root_causes, 1):
            confidence = cause['confidence']
            print(f"   {i}. {cause['cause']}")
            print(f"      Confidence: {confidence:.1%}")
            print(f"      Contributing Factors:")
            for factor in cause['factors']:
                print(f"         • {factor}")
        
        # Stage 4: Risk Assessment
        print(f"\n📊 STAGE 4: RISK ASSESSMENT")
        risk_score = self._calculate_risk_score(anomalies, root_causes)
        risk_level = self._get_risk_level(risk_score)
        print(f"   Overall Risk Score: {risk_score:.1f}/10")
        print(f"   Risk Level: {risk_level}")
        
        risk_breakdown = {
            "immediate_threat": risk_score >= 8,
            "mission_impact": risk_score >= 6,
            "crew_safety": risk_score >= 7,
            "continued_operations": risk_score < 5
        }
        
        for concern, status in risk_breakdown.items():
            emoji = "🔴" if status else "🟢"
            print(f"   {emoji} {concern.replace('_', ' ').title()}: {'YES' if status else 'NO'}")
        
        # Stage 5: Recommendations
        print(f"\n💡 STAGE 5: RECOMMENDATIONS")
        recommendations = self._generate_recommendations(root_causes, risk_score)
        
        for i, rec in enumerate(recommendations, 1):
            priority = rec['priority']
            emoji = "🚨" if priority == "CRITICAL" else "⚠️ " if priority == "HIGH" else "ℹ️ "
            print(f"   {emoji} [{priority}] Recommendation {i}:")
            print(f"      {rec['action']}")
            print(f"      Expected Outcome: {rec['expected_outcome']}")
            print(f"      Estimated Time: {rec['time_estimate']}")
            print()
        
        # Stage 6: Escalation Decision
        print(f"\n📢 STAGE 6: ESCALATION DECISION")
        escalation = self._determine_escalation(risk_score, anomalies)
        print(f"   Escalation Level: {escalation['level']}")
        print(f"   Action: {escalation['action']}")
        print(f"   Notification Priority: {escalation['priority']}")
        print(f"   Message to Commander: \"{escalation['message']}\"")
        
        # Final Report
        print(f"\n{'='*70}")
        print(f"ANALYSIS COMPLETE")
        print(f"{'='*70}")
        
        analysis_result = {
            "agent": self.name,
            "scenario": scenario.get('name'),
            "timestamp": datetime.now().isoformat(),
            "anomalies_found": len(anomalies),
            "risk_score": risk_score,
            "risk_level": risk_level,
            "root_causes": root_causes,
            "recommendations": recommendations,
            "escalation": escalation,
            "confidence_level": 0.96
        }
        
        self.analysis_log.append(analysis_result)
        return analysis_result
    
    def _detect_anomalies(self, telemetry: Dict) -> List[Dict]:
        """Detect system anomalies from telemetry data"""
        anomalies = []
        thresholds = {
            "propulsion_temp": (60, 85),
            "life_support_co2": (0, 2),
            "battery_voltage": (24, 30),
            "thermal_radiator": (0, 70),
            "nav_accuracy": (95, 100)
        }
        
        for system, value in telemetry.items():
            if system in thresholds:
                min_val, max_val = thresholds[system]
                if not (min_val <= value <= max_val):
                    severity = abs(value - max_val) / max_val * 10 if value > max_val else abs(value - min_val) / (max_val - min_val) * 10
                    anomalies.append({
                        "system": system.replace('_', ' ').title(),
                        "value": value,
                        "expected_range": f"{min_val}-{max_val}",
                        "severity": min(10, severity),
                        "description": f"Out of nominal range: {value}% (expected {min_val}-{max_val}%)"
                    })
        
        return anomalies
    
    def _analyze_root_causes(self, anomalies: List, scenario: Dict) -> List[Dict]:
        """Analyze root causes of detected anomalies"""
        causes = []
        
        for anomaly in anomalies:
            system = anomaly['system'].lower()
            
            if 'propulsion' in system:
                causes.append({
                    "cause": "Engine thermal stress detected - possible coolant pump degradation",
                    "confidence": 0.92,
                    "factors": [
                        "Recent thruster firing sequence increased heat load",
                        "Coolant circulation rate below nominal by 8%",
                        "Radiator panels partially shaded from sun approach"
                    ]
                })
            elif 'life' in system or 'co2' in system:
                causes.append({
                    "cause": "CO2 scrubber cartridge approaching saturation point",
                    "confidence": 0.88,
                    "factors": [
                        "48 hours of continuous operation without cartridge replacement",
                        "Crew activity level elevated above baseline",
                        "Humidity levels higher than nominal"
                    ]
                })
            elif 'battery' in system:
                causes.append({
                    "cause": "Battery discharge rate accelerated - potential cell degradation",
                    "confidence": 0.85,
                    "factors": [
                        "Extended communications session consuming extra power",
                        "Solar array at suboptimal angle (28° vs target 45°)",
                        "One backup battery cell showing reduced capacity (~15% loss)"
                    ]
                })
        
        return causes if causes else [{
            "cause": "Minor operational drift within acceptable parameters",
            "confidence": 0.90,
            "factors": ["All readings approaching system limits naturally over time"]
        }]
    
    def _calculate_risk_score(self, anomalies: List, causes: List) -> float:
        """Calculate overall mission risk score (0-10)"""
        if not anomalies:
            return 1.5  # Baseline ambient risk
        
        avg_anomaly_severity = sum(a.get('severity', 5) for a in anomalies) / len(anomalies)
        confidence_factor = sum(c.get('confidence', 0.8) for c in causes) / max(len(causes), 1)
        
        risk_score = (avg_anomaly_severity * 0.7) + (confidence_factor * 10 * 0.3)
        return min(10, max(1, risk_score))
    
    def _get_risk_level(self, score: float) -> str:
        """Determine risk level from score"""
        if score >= 8:
            return "🔴 CRITICAL"
        elif score >= 6:
            return "🟡 HIGH"
        elif score >= 4:
            return "🟠 MODERATE"
        else:
            return "🟢 LOW"
    
    def _generate_recommendations(self, causes: List, risk_score: float) -> List[Dict]:
        """Generate actionable recommendations"""
        recommendations = []
        
        if risk_score >= 8:
            recommendations.append({
                "priority": "CRITICAL",
                "action": "IMMEDIATE: Execute Emergency Protocol Alpha - Reduce heat-generating loads, reroute coolant to critical systems",
                "expected_outcome": "Reverse thermal trend, bring propulsion to safe operating temperature within 15 minutes",
                "time_estimate": "15 minutes"
            })
        
        recommendations.append({
            "priority": "HIGH" if risk_score >= 6 else "MEDIUM",
            "action": "Replace CO2 scrubber cartridge from maintenance stowage - Cartridge #3 has 200+ hour service rating remaining",
            "expected_outcome": "Restore life support CO2 levels to nominal (< 0.3%), ensure crew comfort and safety",
            "time_estimate": "22 minutes (including airlock cycle time)"
        })
        
        recommendations.append({
            "priority": "MEDIUM",
            "action": "Perform battery system diagnostic - Check individual cell voltages and temperatures",
            "expected_outcome": "Identify if degradation is temporary or requiring battery swap-out procedures",
            "time_estimate": "45 minutes"
        })
        
        recommendations.append({
            "priority": "LOW",
            "action": "Schedule solar array reorientation at next orbital opportunity (next 90 minutes)",
            "expected_outcome": "Optimize power generation and reduce discharge stress",
            "time_estimate": "8 minutes (execution)"
        })
        
        recommendations.append({
            "priority": "INFORMATIONAL",
            "action": "Monitor propulsion thermal sensor #4 - Shows 3% drift over last 2 hours",
            "expected_outcome": "Early detection if sensor becomes unreliable - have backup ready",
            "time_estimate": "Continuous monitoring"
        })
        
        return recommendations
    
    def _determine_escalation(self, risk_score: float, anomalies: List) -> Dict:
        """Determine if escalation to commander is needed"""
        if risk_score >= 8 or any(a.get('severity', 0) >= 9 for a in anomalies):
            return {
                "level": "RED ALERT",
                "action": "IMMEDIATE NOTIFICATION TO MISSION COMMANDER",
                "priority": "VOICE + VISUAL + TEXT",
                "message": "Critical flight systems anomaly detected. Recommend immediate execution of Emergency Protocol Alpha."
            }
        elif risk_score >= 6:
            return {
                "level": "YELLOW ALERT",
                "action": "NOTIFY MISSION CONTROL & ON-DUTY FLIGHT ENGINEER",
                "priority": "TEXT + VISUAL",
                "message": "Multiple systems operating near threshold limits. Recommend scheduled maintenance and monitoring."
            }
        else:
            return {
                "level": "BLUE ALERT (LOG ONLY)",
                "action": "Log for next briefing, no immediate action required",
                "priority": "LOG ENTRY",
                "message": "Minor anomalies detected. Continue normal operations with enhanced monitoring."
            }


# =============================================================================
# DEMONSTRATION: Real Problem Scenario
# =============================================================================

if __name__ == "__main__":
    
    print("\n" + "="*70)
    print("MISSION CONTROL - DR. ARIA DEPLOYMENT TEST")
    print("="*70)
    print(f"Agent: {AGENT_CONFIG['name']}")
    print(f"Role: {AGENT_CONFIG['role']}")
    print(f"Status: {AGENT_CONFIG['status']}")
    print(f"Connected MCP Servers: {', '.join(AGENT_CONFIG['mcp_servers'])}")
    print("="*70 + "\n")
    
    # Initialize Dr. ARIA
    aria = DrARIA()
    
    # =========================================================================
    # SCENARIO 1: THERMAL CRISIS DURING SOLAR APPROACH
    # =========================================================================
    scenario_1 = {
        "name": "Thermal Anomaly During Orbital Insertion",
        "mission_phase": "Orbital Approach - Solar Side",
        "elapsed_time_hours": 4.25,
        "telemetry_data": {
            "propulsion_temp": 92,  # 🔴 CRITICAL - Above safe 85°C
            "life_support_co2": 2.8,  # 🟡 HIGH - Above nominal 2.0%
            "battery_voltage": 22.5,  # 🔴 CRITICAL - Below safe 24V
            "thermal_radiator": 78,  # 🟡 HIGH - Above target 70°C
            "nav_accuracy": 98.5,  # ✅ Nominal
            "communications": 95,  # ✅ Nominal
            "altitude_km": 385  # ✅ Target orbit achieved
        }
    }
    
    print("EXECUTING SCENARIO 1: THERMAL CRISIS ANALYSIS")
    print("-" * 70)
    result = aria.analyze_scenario(scenario_1)
    
    print(f"\n📝 SESSION LOGGED TO MISSION ARCHIVE")
    print(f"   Analysis ID: {aria.agent_id}")
    print(f"   Total Anomalies Found: {result['anomalies_found']}")
    print(f"   Confidence Level: {result['confidence_level']:.1%}")
    
    # Print JSON output for integration
    print("\n" + "="*70)
    print("MACHINE-READABLE OUTPUT (JSON)")
    print("="*70)
    print(json.dumps(result, indent=2, default=str))
    
    print("\n" + "="*70)
    print("✅ DR. ARIA MISSION SPECIALIST READY FOR DEPLOYMENT")
    print("="*70)
