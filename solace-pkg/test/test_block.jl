using Test
using OrderedCollections: OrderedDict

@testset "SolaceBlock" begin
    @testset "creation and hash" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST", "STATUS" => "PASS"),
            timestamp="2026-03-03T12:00:00Z")

        @test block.filename == "test.solace"
        @test block.chain_id == "TEST-20260303"
        @test block.timestamp == "2026-03-03T12:00:00Z"
        @test length(block.hash) == 64  # SHA256 hex digest
        @test all(c -> c in "0123456789abcdef", block.hash)
    end

    @testset "verify" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST", "STATUS" => "PASS"),
            timestamp="2026-03-03T12:00:00Z")
        @test verify(block) == true
    end

    @testset "render contains delimiters and hash" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        rendered = render(block)

        @test startswith(rendered, "-----BEGIN SOLACE LOG BLOCK-----")
        @test endswith(rendered, "-----END SOLACE LOG BLOCK-----")
        @test occursin("Hash (SHA256): $(block.hash)", rendered)
        @test occursin("Filename: test.solace", rendered)
        @test occursin("[EVENT] :: TEST", rendered)
        @test occursin(":: EOF ::", rendered)
        # Hash placeholder should NOT appear in rendered output
        @test !occursin("{hash}", rendered)
    end

    @testset "fields in canonical order" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=OrderedDict{String,String}(
                "NOTE" => "last-known-field",
                "EVENT" => "first-known-field",
            ),
            timestamp="2026-03-03T12:00:00Z")
        rendered = render(block)
        event_pos = findfirst("[EVENT]", rendered)
        note_pos = findfirst("[NOTE]", rendered)
        @test event_pos !== nothing
        @test note_pos !== nothing
        @test first(event_pos) < first(note_pos)
    end

    @testset "unknown fields appended" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST", "CUSTOM_FIELD" => "custom_value"),
            timestamp="2026-03-03T12:00:00Z")
        rendered = render(block)
        @test occursin("[CUSTOM_FIELD] :: custom_value", rendered)
    end

    @testset "multiline fields" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("DESCRIPTION" => "line1\nline2\nline3"),
            timestamp="2026-03-03T12:00:00Z")
        rendered = render(block)
        @test occursin("[DESCRIPTION]\nline1\nline2\nline3", rendered)
    end

    @testset "to_dict round-trip" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST", "STATUS" => "PASS"),
            timestamp="2026-03-03T12:00:00Z")
        d = to_dict(block)

        @test d["filename"] == "test.solace"
        @test d["chain_id"] == "TEST-20260303"
        @test d["hash"] == block.hash
        @test d["timestamp"] == "2026-03-03T12:00:00Z"
        @test d["fields"]["EVENT"] == "TEST"
    end

    @testset "from_dict" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        d = to_dict(block)

        block2, tampered = from_dict(d)
        @test tampered == false
        @test block2.filename == block.filename
        @test block2.hash == block.hash
    end

    @testset "from_dict detects tampering" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        d = to_dict(block)
        d["hash"] = "0000000000000000000000000000000000000000000000000000000000000000"

        _, tampered = from_dict(d)
        @test tampered == true
    end

    @testset "auto-sets TIMESTAMP and CHAIN ID" begin
        block = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        @test haskey(block.fields, "TIMESTAMP")
        @test haskey(block.fields, "CHAIN ID")
        @test block.fields["TIMESTAMP"] == "2026-03-03T12:00:00Z"
        @test block.fields["CHAIN ID"] == "TEST-20260303"
    end

    @testset "deterministic hash for same inputs" begin
        block1 = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        block2 = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        @test block1.hash == block2.hash
    end

    @testset "different inputs produce different hashes" begin
        block1 = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "TEST"),
            timestamp="2026-03-03T12:00:00Z")
        block2 = SolaceBlock("test.solace", "TEST-20260303";
            fields=Dict("EVENT" => "DIFFERENT"),
            timestamp="2026-03-03T12:00:00Z")
        @test block1.hash != block2.hash
    end
end
