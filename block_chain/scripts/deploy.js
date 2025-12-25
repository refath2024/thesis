// Script to deploy the DocumentVerification smart contract
const hre = require("hardhat");
const fs = require("fs");

async function main() {
  console.log("Starting deployment of DocumentVerification contract...");
  
  // Get the contract factory
  const DocumentVerification = await hre.ethers.getContractFactory("DocumentVerification");
  
  // Deploy the contract
  console.log("Deploying contract...");
  const documentVerification = await DocumentVerification.deploy();
  
  // Wait for deployment to finish
  await documentVerification.waitForDeployment();
  
  const contractAddress = await documentVerification.getAddress();
  
  console.log("✅ DocumentVerification contract deployed successfully!");
  console.log("📍 Contract Address:", contractAddress);
  console.log("\n🔑 IMPORTANT: Save this address for your Python connector!");
  console.log("\nYou can interact with this contract using:");
  console.log("- Contract Address:", contractAddress);
  console.log("- Network: Hardhat Local Network (http://127.0.0.1:8545)");
  
  // Save deployment info to a file
  const deploymentInfo = {
    contractAddress: contractAddress,
    network: "localhost",
    deploymentTime: new Date().toISOString(),
    chainId: 1337
  };
  
  fs.writeFileSync(
    "deployment-info.json",
    JSON.stringify(deploymentInfo, null, 2)
  );
  console.log("\n💾 Deployment info saved to deployment-info.json");
}

// Execute deployment
main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error("❌ Deployment failed:", error);
    process.exit(1);
  });
