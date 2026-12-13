# Vercel Web Analytics Setup Guide

This document explains how Vercel Web Analytics is configured in this project and how to enable it.

## Current Status

✅ **Vercel Web Analytics is already configured and ready to use!**

The analytics integration has been implemented in the build pipeline and will automatically activate when you enable analytics in your Vercel dashboard.

## How It Works

This project uses a Python-based static site generator. The analytics integration is handled by the `scripts/stage_vercel.py` script, which runs as part of the build process defined in `vercel.json`.

### Build Pipeline

```
Build Command (from vercel.json):
uv run --no-project --with-requirements requirements.txt python scripts/build_articles.py && python scripts/stage_vercel.py
```

1. **Article Generation**: `build_articles.py` generates HTML articles from Markdown sources
2. **Staging & Analytics**: `stage_vercel.py` copies files to `out/` directory and injects analytics scripts

### Analytics Implementation

The `stage_vercel.py` script automatically:

1. Reads Vercel's `VERCEL_OBSERVABILITY_CLIENT_CONFIG` environment variable
2. Extracts the analytics script source URL
3. Injects the analytics loader into all HTML pages (except `insights.html`)
4. Includes privacy-respecting opt-out mechanisms

## Enabling Analytics

Follow these steps to start collecting analytics data:

### 1. Enable in Vercel Dashboard

1. Log into https://vercel.com
2. Select your project (ukvisafolio)
3. Navigate to the **Analytics** tab
4. Click the **Enable** button

### 2. Deploy Your Project

If your project is already deployed:
- Trigger a new deployment (push to main branch or redeploy from dashboard)

If deploying for the first time:
- Push your code to the connected Git repository
- Vercel will automatically build and deploy

### 3. Verify Analytics is Working

After deployment:

1. Visit your website
2. Open browser DevTools → Network tab
3. Look for requests to `/_vercel/insights/view` or similar Vercel analytics endpoints
4. Check your Vercel dashboard → Analytics tab for data (may take a few minutes to appear)

## Privacy Features

The implementation includes several privacy-respecting features:

### Opt-Out Mechanism

Users can opt out of analytics by:

1. **URL Parameter**: Visit any page with `?analytics=off` query parameter
   - Example: `https://ukvisafolio.com/?analytics=off`
   - This sets a persistent localStorage flag

2. **LocalStorage**: Users with `stratovisa.analytics.exclude` or `ukvf-nocount` set to "1" will be excluded

### No Tracking on Insights Page

The `insights.html` page is explicitly excluded from analytics tracking.

## Technical Details

### Script Injection Code

The analytics loader is injected into the `<head>` section of each HTML page:

```javascript
<script>
(() => {
    const key = "stratovisa.analytics.exclude";
    if (new URLSearchParams(location.search).get("analytics") === "off") {
        try { localStorage.setItem(key, "1"); } catch {}
        return;
    }
    try {
        if (localStorage.getItem(key) === "1" || localStorage.getItem("ukvf-nocount") === "1") return;
    } catch {}
    const script = document.createElement("script");
    script.src = "/_vercel/insights/script.js";
    document.head.appendChild(script);
})();
</script>
```

### Environment Variables

The script reads from Vercel's automatic environment variable:
- `VERCEL_OBSERVABILITY_CLIENT_CONFIG`: JSON object containing analytics configuration
  - Format: `{"analytics": {"scriptSrc": "/_vercel/insights/script.js"}}`
  - Automatically set by Vercel when analytics is enabled

### File Locations

- **Build Script**: `scripts/stage_vercel.py`
- **Build Config**: `vercel.json`
- **Output Directory**: `out/` (defined in `vercel.json`)

## Troubleshooting

### Analytics Not Showing in Dashboard

1. **Check if enabled**: Verify analytics is enabled in Vercel dashboard
2. **Wait for data**: Initial data may take 5-10 minutes to appear
3. **Verify deployment**: Ensure the latest deployment includes the build script
4. **Check environment**: Verify `VERCEL_OBSERVABILITY_CLIENT_CONFIG` is set (automatic when enabled)

### Script Not Loading

1. **Check browser console**: Look for JavaScript errors
2. **Verify network requests**: Check DevTools → Network for analytics requests
3. **Test without opt-out**: Clear localStorage and remove `?analytics=off` parameter
4. **Inspect HTML**: View page source and verify analytics script is in `<head>`

### No Build Errors

1. **Install dependencies**: `pip install -r requirements.txt`
2. **Run build locally**: `python scripts/build_articles.py && python scripts/stage_vercel.py`
3. **Check Python version**: Requires Python 3.7+
4. **Verify file structure**: Ensure `out/` directory is created with HTML files

## Testing Locally

To test the build process locally:

```bash
# Install Python dependencies
pip install -r requirements.txt

# Generate articles
python scripts/build_articles.py

# Stage files for Vercel (without analytics, as env var won't be set)
python scripts/stage_vercel.py

# Check output
ls -la out/
```

Note: Analytics script won't be injected locally unless you manually set the `VERCEL_OBSERVABILITY_CLIENT_CONFIG` environment variable.

## Additional Resources

- [Vercel Analytics Documentation](https://vercel.com/docs/analytics)
- [Vercel Analytics Quickstart](https://vercel.com/docs/analytics/quickstart)
- [Vercel Analytics Package](https://vercel.com/docs/analytics/package)

## Support

For issues related to:
- **Analytics setup**: Check Vercel Analytics documentation
- **Build process**: Review `scripts/stage_vercel.py` and `vercel.json`
- **Data collection**: Contact Vercel support or check dashboard

---

**Last Updated**: December 2026  
**Status**: ✅ Configured and ready to use
