using Test

@testset "Parse" begin
    @testset "parse single block" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST", "STATUS" => "PASS"),
            timestamp="2026-03-03T12:00:00Z")
        rendered = render(block)

        parsed, stored_hash = parse_block(rendered)
        @test parsed.filename == "test.solace"
        @test parsed.chain_id == "TEST-20260303"
        @test stored_hash == block.hash
        @test parsed.fields["EVENT"] == "TEST"
        @test parsed.fields["STATUS"] == "PASS"
    end

    @testset "parse block hash verification" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        rendered = render(block)

        parsed, stored_hash = parse_block(rendered)
        @test parsed.hash == stored_hash
    end

    @testset "parse chain" begin
        chain = SolaceChain(chain_prefix="TEST"; date="20260303")
        add!(chain, "s1.solace", Dict("EVENT" => "E1"))
        add!(chain, "s2.solace", Dict("EVENT" => "E2"))
        rendered = Solace.render(chain)

        results = parse_chain(rendered)
        @test length(results) == 2
        @test results[1][1].filename == "s1.solace"
        @test results[2][1].filename == "s2.solace"
    end

    @testset "parse empty text" begin
        results = parse_chain("")
        @test isempty(results)
    end

    @testset "inspect_file" begin
        tmp = mktempdir()
        chain = SolaceChain(chain_prefix="INSPECT"; date="20260303")
        add!(chain, "s1.solace", Dict("EVENT" => "E1", "STATUS" => "OK"))
        solace_path, _ = save_chain(chain, joinpath(tmp, "test.solace"))

        buf = IOBuffer()
        inspect_file(solace_path; io=buf)
        output = String(take!(buf))

        @test occursin("Block 1: s1.solace", output)
        @test occursin("MATCH", output)
        @test occursin("[EVENT]: E1", output)

        rm(tmp; recursive=true)
    end
end
