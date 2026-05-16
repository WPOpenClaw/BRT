<?php
/**
 * nullapi.ai — Security report intake form.
 *
 * Server-side: validates submission, scrubs header-injection risk,
 * routes to internal security mailbox via mail(). No public email
 * address is rendered on the page; the form IS the contact channel.
 *
 * Anti-spam: honeypot field + form-render timestamp floor.
 * No CAPTCHA — friction for legitimate researchers is the wrong
 * trade for what is already a niche, low-volume intake surface.
 *
 * Header injection: user input is scrubbed of CR/LF before any
 * value reaches the mail() headers or subject line. Body content
 * is plaintext and not vulnerable to header injection.
 */

declare(strict_types=1);

$errors = [];
$status = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Honeypot — hidden field bots tend to fill, humans cannot see.
    if (!empty($_POST['website'] ?? '')) {
        // Silent success for bots — no error feedback to refine attacks.
        header('Location: /security/report?status=ok');
        exit;
    }

    // Time trap — form rendered less than 3s ago is almost certainly a bot.
    $form_time = (int) ($_POST['form_time'] ?? 0);
    if ($form_time === 0 || (time() - $form_time) < 3) {
        $errors[] = 'Form submitted too quickly. Please review and resubmit.';
    }

    $type = trim((string) ($_POST['type'] ?? ''));
    $component = trim((string) ($_POST['component'] ?? ''));
    $steps = trim((string) ($_POST['steps'] ?? ''));
    $impact = trim((string) ($_POST['impact'] ?? ''));
    $contact = trim((string) ($_POST['contact'] ?? ''));
    $details = trim((string) ($_POST['details'] ?? ''));

    if ($type === '') {
        $errors[] = 'Type of issue is required.';
    }
    if ($steps === '') {
        $errors[] = 'Steps to reproduce are required.';
    }
    if (strlen($steps) > 8000) {
        $errors[] = 'Steps to reproduce too long (max 8000 characters).';
    }
    if (strlen($details) > 8000) {
        $errors[] = 'Additional details too long (max 8000 characters).';
    }
    if (strlen($type) > 200) {
        $errors[] = 'Type of issue too long (max 200 characters).';
    }
    if (strlen($component) > 500) {
        $errors[] = 'Component/URL too long (max 500 characters).';
    }
    if (strlen($contact) > 500) {
        $errors[] = 'Contact field too long (max 500 characters).';
    }

    if (empty($errors)) {
        // Scrub CR/LF from any value that reaches the headers or subject
        // line — these are the only fields where injection is possible.
        $scrub = static fn(string $v): string => str_replace(["\r", "\n"], ['', ' '], $v);

        $safe_type = $scrub($type);
        $safe_component = $scrub($component);
        $safe_contact = $scrub($contact);

        $to = 'security@nullapi.ai';
        $subject = '[security.txt] ' . substr($safe_type, 0, 80);

        $body = "nullapi.ai security disclosure submission\n";
        $body .= str_repeat('=', 50) . "\n\n";
        $body .= "Type of issue:\n$safe_type\n\n";
        $body .= "Component/URL affected:\n$safe_component\n\n";
        $body .= "Steps to reproduce:\n$steps\n\n";
        $body .= "Potential impact:\n" . ($impact !== '' ? $impact : '(not provided)') . "\n\n";
        $body .= "Reporter contact:\n" . ($safe_contact !== '' ? $safe_contact : '(anonymous)') . "\n\n";
        if ($details !== '') {
            $body .= "Additional details:\n$details\n\n";
        }
        $body .= str_repeat('=', 50) . "\n";
        $body .= 'Submitted: ' . gmdate('Y-m-d H:i:s') . " UTC\n";
        $body .= 'Source IP: ' . ($_SERVER['REMOTE_ADDR'] ?? 'unknown') . "\n";
        $ua = (string) ($_SERVER['HTTP_USER_AGENT'] ?? 'unknown');
        $body .= 'User-Agent: ' . substr($scrub($ua), 0, 200) . "\n";

        $headers = "From: noreply@nullapi.ai\r\n";
        $headers .= "Reply-To: noreply@nullapi.ai\r\n";
        $headers .= "X-Mailer: nullapi.ai-security-form\r\n";
        $headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

        if (@mail($to, $subject, $body, $headers)) {
            header('Location: /security/report?status=ok');
            exit;
        }

        $errors[] = 'Could not send report at this time. Please try again, or open an issue at badapi.org marked "security-channel-down".';
    }
}

$show_success = (($_GET['status'] ?? '') === 'ok');
$form_time = time();

// Escape helper for HTML output of repopulated form values.
$h = static fn(string $v): string => htmlspecialchars($v, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
?>
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Report a Security Issue — nullapi.ai</title>
  <meta name="description" content="Report a security issue affecting nullapi.ai via our server-side form. Coordinated disclosure preferred.">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" type="image/jpeg" href="/logo.jpg">
  <link rel="shortcut icon" type="image/jpeg" href="/logo.jpg">
  <link rel="apple-touch-icon" href="/logo.jpg">
  <link rel="canonical" href="https://nullapi.ai/security/report">
  <meta name="robots" content="index, follow">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <header class="site-header">
    <div class="container">
      <a class="brand" href="/" aria-label="nullapi.ai home">
        <img src="/logo.jpg" alt="nullapi.ai" class="brand-logo" width="140" height="40">
      </a>
      <nav class="site-nav" aria-label="Primary">
        <a href="/#what">What this is</a>
        <a href="/#byom">How it works</a>
        <a href="/#hedges">Honest hedges</a>
        <a href="https://badapi.org/" rel="external">badapi</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="section section-light" aria-labelledby="page-heading">
      <div class="container content-column">
        <h1 id="page-heading">Report a Security Issue</h1>
        <p class="anchor-line">
          Coordinated disclosure preferred. Good-faith research not pursued.
          Please read the
          <a href="/security/vulnerability-disclosure">disclosure policy</a>
          before reporting.
        </p>
      </div>
    </section>

<?php if ($show_success): ?>
    <section class="section" aria-labelledby="success-heading">
      <div class="container content-column">
        <div class="banner banner-success">
          <h2 id="success-heading">Report received</h2>
          <p>
            Your report has been routed to our security team. We aim
            to acknowledge receipt within 7 business days (best-effort,
            not an SLA).
          </p>
          <p>
            If you provided contact details, we will be in touch once
            we have triaged the report. If you did not, this page is
            the only confirmation you will receive — please retain
            this acknowledgement for your records.
          </p>
          <p>
            <a href="/security/report">Submit another report</a>
            &nbsp;·&nbsp;
            <a href="/security/vulnerability-disclosure">Read the policy</a>
            &nbsp;·&nbsp;
            <a href="/">Return home</a>
          </p>
        </div>
      </div>
    </section>
<?php else: ?>
    <section class="section" aria-labelledby="form-heading">
      <div class="container content-column">
        <h2 id="form-heading">Submit a report</h2>
        <p>
          All fields except where marked optional help us triage. The
          form routes directly to the security mailbox — no third party
          sits between you and us.
        </p>

<?php if (!empty($errors)): ?>
        <div class="banner banner-error" role="alert">
          <h3>Please fix the following:</h3>
          <ul>
<?php foreach ($errors as $err): ?>
            <li><?= $h($err) ?></li>
<?php endforeach; ?>
          </ul>
        </div>
<?php endif; ?>

        <form method="POST" action="/security/report" novalidate>
          <input type="hidden" name="form_time" value="<?= $form_time ?>">

          <div class="honeypot-field" aria-hidden="true">
            <label for="website">Website (leave blank)</label>
            <input type="text" id="website" name="website" tabindex="-1" autocomplete="off">
          </div>

          <div class="form-group">
            <label for="type">Type of issue<span class="required">*</span></label>
            <input type="text" id="type" name="type" required maxlength="200" value="<?= $h((string) ($_POST['type'] ?? '')) ?>" placeholder="e.g. XSS, injection, auth bypass, info disclosure">
            <span class="hint">A short descriptor we can use as a triage tag.</span>
          </div>

          <div class="form-group">
            <label for="component">URL or component affected</label>
            <input type="text" id="component" name="component" maxlength="500" value="<?= $h((string) ($_POST['component'] ?? '')) ?>" placeholder="e.g. https://nullapi.ai/...">
            <span class="hint">Where on nullapi.ai you encountered the issue.</span>
          </div>

          <div class="form-group">
            <label for="steps">Steps to reproduce<span class="required">*</span></label>
            <textarea id="steps" name="steps" rows="6" required maxlength="8000"><?= $h((string) ($_POST['steps'] ?? '')) ?></textarea>
            <span class="hint">Minimal steps to demonstrate the issue. Request method, payload, expected vs observed.</span>
          </div>

          <div class="form-group">
            <label for="impact">Potential impact</label>
            <textarea id="impact" name="impact" rows="3" maxlength="2000"><?= $h((string) ($_POST['impact'] ?? '')) ?></textarea>
            <span class="hint">Your assessment of severity. We may classify differently and will explain why.</span>
          </div>

          <div class="form-group">
            <label for="contact">Your contact (optional)</label>
            <input type="text" id="contact" name="contact" maxlength="500" value="<?= $h((string) ($_POST['contact'] ?? '')) ?>" placeholder="email, pseudonym, or leave blank for anonymous">
            <span class="hint">If you need a secure channel (PGP, Signal), say so here and we will arrange one.</span>
          </div>

          <div class="form-group">
            <label for="details">Additional details</label>
            <textarea id="details" name="details" rows="6" maxlength="8000"><?= $h((string) ($_POST['details'] ?? '')) ?></textarea>
            <span class="hint">Screenshots, PoC code, related links, anything else useful.</span>
          </div>

          <button type="submit" class="submit-button">Submit report</button>
        </form>
      </div>
    </section>
<?php endif; ?>

    <section class="section section-light" aria-labelledby="next-heading">
      <div class="container content-column">
        <h2 id="next-heading">What happens after you send</h2>
        <ol class="pillars" style="grid-template-columns:1fr;">
          <li>
            <h3>Acknowledgement</h3>
            <p>
              We aim to acknowledge receipt within 7 business days. If
              you do not hear from us in that window and you provided
              contact details, please resubmit — your original message
              may have been lost.
            </p>
          </li>
          <li>
            <h3>Triage</h3>
            <p>
              We assess severity, scope, and reproducibility. We may
              ask follow-up questions. Our severity assessment may
              differ from yours; we will explain our reasoning.
            </p>
          </li>
          <li>
            <h3>Remediation</h3>
            <p>
              We work on a fix. Timeline depends on severity,
              complexity, and current capacity. We will communicate
              what we know as we know it.
            </p>
          </li>
          <li>
            <h3>Coordinated disclosure</h3>
            <p>
              Default 90-day window from acknowledgement, or upon
              fix deployment, whichever comes first. See the
              <a href="/security/vulnerability-disclosure#coordinated-heading">disclosure policy</a>
              for details.
            </p>
          </li>
        </ol>
      </div>
    </section>

    <section class="section" aria-labelledby="not-security-heading">
      <div class="container content-column">
        <h2 id="not-security-heading">Not a security issue?</h2>
        <p>
          For non-security issues (bugs, feature requests, general
          questions about the framework), please use the
          <a href="https://badapi.org/" rel="external">badapi.org</a>
          open-source repository's issue tracker. Security intake is
          intentionally narrow so urgent reports are not buried.
        </p>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container">
      <p class="footer-line">
        nullapi.ai — the verification layer behind whatever you're using.
      </p>
      <p class="footer-meta">
        Sister project: <a href="https://badapi.org/" rel="external">badapi.org</a> (open-source / research). &nbsp;·&nbsp;
        ORCID <a href="https://orcid.org/0009-0004-8489-0449" rel="external">0009-0004-8489-0449</a>.
      </p>
      <p class="footer-meta">
        Powered by <a href="https://badapi.org/" rel="external">BI</a> — open source, removable, voluntary attribution.
      </p>
      <p class="footer-meta footer-fineprint">
        © 2026 NullAPI. Built with discipline, hedged where the framing layer needs it.
      </p>
    </div>
  </footer>
</body>
</html>