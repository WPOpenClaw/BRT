using Test

@testset "SolaceChain" begin
    @testset "creation" begin
        chain = SolaceChain(chain_prefix="TEST"; date="20260303")
        @test chain_id(chain) == "TEST-20260303"
        @test isempty(chain.blocks)
    end

    @testset "add blocks" begin
        chain = SolaceChain(chain_prefix="TEST"; date="20260303")
        b1 = add!(chain, "step1.solace", Dict("EVENT" => "STEP_1", "STATUS" => "OK"))
        b2 = add!(chain, "step2.solace", Dict("EVENT" => "STEP_2", "STATUS" => "OK"))

        @test length(chain.blocks) == 2
        @test b1.chain_id == "TEST-20260303-001"
        @test b2.chain_id == "TEST-20260303-002"
    end

    @testset "chain linking via PREV_HASH" begin
        chain = SolaceChain(chain_prefix="TEST"; date="20260303")
        b1 = add!(chain, "step1.solace", Dict("EVENT" => "STEP_1"))
        b2 = add!(chain, "step2.solace", Dict("EVENT" => "STEP_2"))

        @test !haskey(b1.fields, "PREV_HASH")
        @test haskey(b2.fields, "PREV_HASH")
        @test b2.fields["PREV_HASH"] == b1.hash
    end

    @testset "verify_all on valid chain" begin
        chain = SolaceChain(chain_prefix="TEST"; date="20260303")
        add!(chain, "s1.solace", Dict("EVENT" => "E1"))
        add!(chain, "s2.solace", Dict("EVENT" => "E2"))
        add!(chain, "s3.solace", Dict("EVENT" => "E3"))

        valid, errors = verify_all(chain)
        @test valid == true
        @test isempty(errors)
    end

    @testset "render" begin
        chain = SolaceChain(chain_prefix="TEST"; date="20260303")
        add!(chain, "s1.solace", Dict("EVENT" => "E1"))
        rendered = Solace.render(chain)

        @test occursin("# SOLACE CHAIN: TEST-20260303", rendered)
        @test occursin("# Blocks: 1", rendered)
        @test occursin("-----BEGIN SOLACE LOG BLOCK-----", rendered)
        @test occursin("# Chain integrity: VALID", rendered)
    end

    @testset "save and load round-trip" begin
        chain = SolaceChain(chain_prefix="ROUNDTRIP"; date="20260303")
        add!(chain, "s1.solace", Dict("EVENT" => "E1", "STATUS" => "OK"))
        add!(chain, "s2.solace", Dict("EVENT" => "E2", "STATUS" => "OK"))

        tmp = mktempdir()
        solace_path, json_path = save_chain(chain, joinpath(tmp, "test.solace"))

        @test isfile(solace_path)
        @test isfile(json_path)

        # Load and verify
        loaded = load_chain(json_path)
        @test chain_id(loaded) == chain_id(chain)
        @test length(loaded.blocks) == 2
        @test loaded.blocks[1].hash == chain.blocks[1].hash
        @test loaded.blocks[2].hash == chain.blocks[2].hash

        valid, errors = verify_all(loaded)
        @test valid == true

        rm(tmp; recursive=true)
    end

    @testset "empty chain" begin
        chain = SolaceChain(chain_prefix="EMPTY"; date="20260303")
        valid, errors = verify_all(chain)
        @test valid == true
        @test isempty(errors)
    end
end
