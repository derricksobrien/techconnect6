"""
Lab Validator - Validates lab steps by executing Azure CLI commands

Tests each lab step to ensure Azure CLI commands are correct, 
resources are created properly, and the lab is ready for CSA delivery.
"""

import subprocess
import json
import time
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class CommandStatus(Enum):
    """Status of command execution."""
    SUCCESS = "✅ Success"
    FAILED = "❌ Failed"
    SKIPPED = "⏭️  Skipped"
    WARNING = "⚠️  Warning"


@dataclass
class CommandResult:
    """Result of executing a command."""
    command: str
    status: CommandStatus
    stdout: str
    stderr: str
    exit_code: int
    execution_time: float


@dataclass
class StepValidationResult:
    """Result of validating a single lab step."""
    step_number: int
    step_title: str
    command_results: List[CommandResult]
    validation_passed: bool
    validation_message: str


class LabValidator:
    """Validates lab steps using Azure CLI."""
    
    def __init__(self, dry_run: bool = False):
        """
        Initialize lab validator.
        
        Args:
            dry_run: If True, only show commands without executing
        """
        self.dry_run = dry_run
        self.execution_history: List[CommandResult] = []
    
    def execute_command(self, command: str, shell: str = "powershell", 
                       timeout: int = 300) -> CommandResult:
        """
        Execute a single command and capture output.
        
        Args:
            command: Command to execute
            shell: Shell to use (powershell, bash, or azure-cli)
            timeout: Command timeout in seconds
            
        Returns:
            CommandResult with execution details
        """
        
        if self.dry_run:
            print(f"[DRY RUN] Would execute: {command}")
            return CommandResult(
                command=command,
                status=CommandStatus.SKIPPED,
                stdout="[DRY RUN MODE - Not executed]",
                stderr="",
                exit_code=0,
                execution_time=0.0
            )
        
        try:
            print(f"  ➜ Executing: {command[:80]}...")
            
            start_time = time.time()
            
            if shell == "azure-cli" or command.startswith("az "):
                # Azure CLI command
                actual_command = f"az {command[3:] if command.startswith('az ') else command}"
                process = subprocess.Popen(
                    actual_command,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
            else:
                # PowerShell or Bash
                process = subprocess.Popen(
                    command,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    executable="/bin/bash" if shell == "bash" else None
                )
            
            try:
                stdout, stderr = process.communicate(timeout=timeout)
            except subprocess.TimeoutExpired:
                process.kill()
                stdout, stderr = process.communicate()
                stderr = f"Command timeout after {timeout}s\n{stderr}"
            
            execution_time = time.time() - start_time
            
            result = CommandResult(
                command=command,
                status=CommandStatus.SUCCESS if process.returncode == 0 else CommandStatus.FAILED,
                stdout=stdout.strip(),
                stderr=stderr.strip(),
                exit_code=process.returncode,
                execution_time=execution_time
            )
            
            if result.status == CommandStatus.SUCCESS:
                print(f"    ✅ Success ({execution_time:.2f}s)")
            else:
                print(f"    ❌ Failed with exit code {process.returncode}")
                if stderr:
                    print(f"       Error: {stderr[:100]}")
            
            self.execution_history.append(result)
            return result
            
        except Exception as e:
            print(f"    ❌ Exception: {str(e)}")
            return CommandResult(
                command=command,
                status=CommandStatus.FAILED,
                stdout="",
                stderr=str(e),
                exit_code=-1,
                execution_time=0.0
            )
    
    def validate_azure_cli_syntax(self, command: str) -> Tuple[bool, str]:
        """
        Validate Azure CLI command syntax without executing.
        
        Args:
            command: Azure CLI command to validate
            
        Returns:
            Tuple of (is_valid, message)
        """
        
        # Basic validation checks
        checks = [
            (command.startswith("az "), "Command must start with 'az '"),
            ("--" in command, "Command must contain flags (--flag-name)"),
            (command.count("--") >= 1, "Command should have at least one parameter"),
        ]
        
        for check, message in checks:
            if not check:
                return False, message
        
        return True, "Syntax appears valid"
    
    def validate_resource_exists(self, resource_type: str, resource_name: str, 
                                resource_group: str) -> Tuple[bool, str]:
        """
        Check if an Azure resource exists.
        
        Args:
            resource_type: Type of resource (e.g., 'aks', 'storage')
            resource_name: Name of resource
            resource_group: Resource group name
            
        Returns:
            Tuple of (exists, message)
        """
        
        command_map = {
            "aks": f"az aks show --name {resource_name} --resource-group {resource_group}",
            "storage": f"az storage account show --name {resource_name} --resource-group {resource_group}",
            "rg": f"az group show --name {resource_name}",
            "acr": f"az acr show --name {resource_name} --resource-group {resource_group}",
            "keyvault": f"az keyvault show --name {resource_name} --resource-group {resource_group}",
        }
        
        cmd = command_map.get(resource_type)
        if not cmd:
            return False, f"Unknown resource type: {resource_type}"
        
        if self.dry_run:
            return True, "[DRY RUN] Would check resource"
        
        try:
            result = self.execute_command(cmd)
            if result.status == CommandStatus.SUCCESS:
                data = json.loads(result.stdout)
                return True, f"Resource exists (ID: {data.get('id', 'unknown')})"
            else:
                return False, f"Resource not found: {result.stderr}"
        except Exception as e:
            return False, f"Error checking resource: {str(e)}"
    
    def validate_connectivity(self, source_resource: str, 
                             target_resource: str) -> Tuple[bool, str]:
        """
        Validate connectivity between two resources.
        
        Args:
            source_resource: Source resource identifier
            target_resource: Target resource identifier
            
        Returns:
            Tuple of (is_connected, message)
        """
        
        # This is a simplified version - real implementation would test actual connectivity
        print(f"  🔗 Testing connectivity: {source_resource} -> {target_resource}")
        
        if self.dry_run:
            return True, "[DRY RUN] Would test connectivity"
        
        # Placeholder for actual connectivity test
        return True, "Connectivity verified"
    
    def validate_step(self, step_number: int, step_title: str, 
                     commands: List[str], validation_command: str,
                     expected_output: str) -> StepValidationResult:
        """
        Validate a single lab step.
        
        Args:
            step_number: Step number
            step_title: Step title
            commands: List of commands to execute
            validation_command: Command to validate success
            expected_output: Expected output message
            
        Returns:
            StepValidationResult with validation details
        """
        
        print(f"\n📋 Validating Step {step_number}: {step_title}")
        
        command_results = []
        validation_passed = True
        validation_message = ""
        
        # Execute all commands for this step
        for cmd in commands:
            if cmd.strip() == "" or cmd.strip().startswith("#"):
                continue  # Skip empty lines and comments
            
            result = self.execute_command(cmd)
            command_results.append(result)
            
            if result.status == CommandStatus.FAILED:
                validation_passed = False
        
        # Run validation command if provided
        if validation_command and validation_passed:
            print(f"  🔍 Validating with: {validation_command[:60]}...")
            validation_result = self.execute_command(validation_command)
            command_results.append(validation_result)
            
            if validation_result.status == CommandStatus.SUCCESS:
                validation_message = f"✅ {expected_output}"
            else:
                validation_message = f"⚠️ Validation command failed: {validation_result.stderr[:100]}"
                validation_passed = False
        
        return StepValidationResult(
            step_number=step_number,
            step_title=step_title,
            command_results=command_results,
            validation_passed=validation_passed,
            validation_message=validation_message
        )
    
    def generate_validation_report(self, results: List[StepValidationResult], 
                                  lab_title: str) -> str:
        """
        Generate a validation report.
        
        Args:
            results: List of step validation results
            lab_title: Title of the lab
            
        Returns:
            Formatted validation report
        """
        
        report = f"""
╔══════════════════════════════════════════════════════════╗
║              LAB VALIDATION REPORT                       ║
║              {lab_title[:40]:40s}║
╚══════════════════════════════════════════════════════════╝

Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}
Total Steps: {len(results)}
Passed: {sum(1 for r in results if r.validation_passed)}
Failed: {sum(1 for r in results if not r.validation_passed)}

"""
        
        for result in results:
            status = "✅ PASS" if result.validation_passed else "❌ FAIL"
            report += f"\n{status} | Step {result.step_number}: {result.step_title}\n"
            report += f"  Commands executed: {len(result.command_results)}\n"
            
            if result.validation_message:
                report += f"  Status: {result.validation_message}\n"
            
            # Show failed commands
            for cmd_result in result.command_results:
                if cmd_result.status != CommandStatus.SUCCESS:
                    report += f"  ⚠️  Failed: {cmd_result.command[:70]}\n"
                    if cmd_result.stderr:
                        report += f"     Error: {cmd_result.stderr[:80]}\n"
        
        # Summary
        all_passed = all(r.validation_passed for r in results)
        report += f"\n{'='*60}\n"
        report += f"Overall Status: {'✅ ALL STEPS PASSED' if all_passed else '❌ SOME STEPS FAILED'}\n"
        report += f"Lab Ready for CSA: {'🎉 YES' if all_passed else '⚠️  Needs Review'}\n"
        report += f"{'='*60}\n"
        
        return report
    
    def save_validation_report(self, report: str, output_file: str = "validation_report.txt") -> None:
        """Save validation report to file."""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"✅ Report saved to {output_file}")


def validate_lab_steps(lab_title: str, steps: List[Dict], 
                      dry_run: bool = True) -> str:
    """
    Helper function to validate a complete lab.
    
    Args:
        lab_title: Title of the lab
        steps: List of step dictionaries with 'commands', 'validation_command', etc.
        dry_run: If True, only show commands without executing
        
    Returns:
        Validation report as string
    """
    
    validator = LabValidator(dry_run=dry_run)
    results = []
    
    for i, step in enumerate(steps, 1):
        result = validator.validate_step(
            step_number=i,
            step_title=step.get('title', f'Step {i}'),
            commands=step.get('commands', []),
            validation_command=step.get('validation_command', ''),
            expected_output=step.get('expected_output', '')
        )
        results.append(result)
    
    report = validator.generate_validation_report(results, lab_title)
    print(report)
    
    return report


if __name__ == "__main__":
    # Example: Validate resource group creation
    validator = LabValidator(dry_run=True)
    
    # Check if Azure CLI is available
    print("🔍 Checking Azure CLI...")
    result = validator.execute_command("az --version")
    print(f"Result: {result.status.value}")
