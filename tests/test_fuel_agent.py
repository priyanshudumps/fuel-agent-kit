import pytest
from fuel_agent import FuelAgent, FuelAgentConfig

@pytest.mark.asyncio
async def test_fuel_agent_initialization():
    config = FuelAgentConfig(
        wallet_private_key="test-private-key",
        model="test-model"
    )
    agent = FuelAgent(config)
    assert agent.wallet.private_key == "test-private-key"
    assert agent.provider is not None

@pytest.mark.asyncio
async def test_swap_exact_input():
    config = FuelAgentConfig(
        wallet_private_key="test-private-key",
        model="test-model"
    )
    agent = FuelAgent(config)
    params = SwapExactInputParams(
        amount="1",
        from_symbol="ETH",
        to_symbol="USDC",
        slippage=0.02
    )
    result = await agent.swap_exact_input(params)
    assert result is not None
=======